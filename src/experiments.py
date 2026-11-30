import csv
import json
import platform
from collections import defaultdict
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path
from statistics import NormalDist, mean, stdev

from numpy.random import SeedSequence
from scipy.stats import t

from .config import (
    BASE, COMPLIANCE_TARGET, EXTRA_LIMIT_MIN, IMPROVEMENT_SCENARIOS, LABOR_VARIATION,
    LOAD, MATERIAL_VARIATION, PENDING_LIMIT, PRICE_VARIATION, STATIONS, Scenario, Workshop,
)
from .metrics import summarize_day
from .model import simulate_day


def replica_seeds(master_seed: int, replicas: int) -> list[int]:
    return [int(child.generate_state(1, dtype="uint64")[0]) for child in SeedSequence(master_seed).spawn(replicas)]


def simulate_scenarios(base: Workshop, scenarios: tuple[Scenario, ...], seeds: list[int]) -> tuple[list, list]:
    days, stations = [], []
    for scenario in scenarios:
        workshop = scenario.configure(base)
        for replica, seed in enumerate(seeds, start=1):
            daily, by_station = summarize_day(simulate_day(workshop, seed), workshop, scenario)
            identity = {"escenario": scenario.code, "factor": scenario.factor, "replica": replica, "semilla": seed}
            days.append({**identity, **daily})
            stations.extend({**identity, "estacion": name, **values} for name, values in by_station.items())
    return days, stations


def confidence_summary(values: list) -> dict:
    observed = [value for value in values if value is not None]
    n = len(observed)
    if n < 2:
        return {"n": n, "media": observed[0] if n else None, "de": None, "ic95_inf": None, "ic95_sup": None}
    average, deviation = mean(observed), stdev(observed)
    half_width = float(t.ppf(0.975, n - 1)) * deviation / n**0.5
    return {"n": n, "media": average, "de": deviation, "ic95_inf": average - half_width, "ic95_sup": average + half_width}


def proportion_summary(values: list) -> dict:
    n = len(values)
    if n == 0:
        return confidence_summary(values)
    proportion = mean(values)
    z = NormalDist().inv_cdf(0.975)
    denominator = 1 + z**2 / n
    center = (proportion + z**2 / (2 * n)) / denominator
    width = z * (proportion * (1 - proportion) / n + z**2 / (4 * n**2))**0.5 / denominator
    return {
        "n": n, "media": proportion, "de": stdev(values) if n > 1 else None,
        "ic95_inf": max(0.0, center - width), "ic95_sup": min(1.0, center + width),
    }


def aggregate(rows: list[dict], keys: tuple[str, ...], proportions: tuple[str, ...] = ()) -> list[dict]:
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row[key] for key in keys)].append(row)

    summaries = []
    for key, group in groups.items():
        identity = dict(zip(keys, key, strict=True))
        for metric in group[0].keys() - {*keys, "replica", "semilla"}:
            summarize = proportion_summary if metric in proportions else confidence_summary
            summaries.append({**identity, "indicador": metric, **summarize([row[metric] for row in group])})
    return sorted(summaries, key=lambda row: (*(row[key] for key in keys), row["indicador"]))


def paired_changes(rows: list[dict]) -> list[dict]:
    base = {row["semilla"]: row for row in rows if row["escenario"] == "E0"}
    deltas = []
    for row in rows:
        reference = base[row["semilla"]]
        deltas.append({
            "escenario": row["escenario"], "factor": row["factor"],
            **{
                metric: value - reference[metric] if value is not None and reference[metric] is not None else None
                for metric, value in row.items() if metric not in {"escenario", "factor", "replica", "semilla"}
            },
        })
    return aggregate(deltas, ("escenario", "factor"))


def operational_compliance(days: list[dict]) -> list[dict]:
    groups = defaultdict(list)
    for row in days:
        groups[row["escenario"], row["factor"]].append(row)
    results = []
    for (code, factor), group in groups.items():
        eligible = [row for row in group if row["fraccion_pendiente_cierre"] is not None]
        extra_ok = [row["extra_min"] <= EXTRA_LIMIT_MIN for row in eligible]
        pending_ok = [row["fraccion_pendiente_cierre"] <= PENDING_LIMIT for row in eligible]
        joint = [a and b for a, b in zip(extra_ok, pending_ok, strict=True)]
        fraction = proportion_summary(joint)
        results.append({
            "escenario": code, "factor": factor, "replicas": len(group), "n": len(eligible),
            "cumplen_tiempo": sum(extra_ok), "cumplen_pendientes": sum(pending_ok), "cumplen_ambas": sum(joint),
            "fraccion_cumple_ambas": fraction["media"], "ic95_inf": fraction["ic95_inf"],
            "ic95_sup": fraction["ic95_sup"], "meta_aspiracional": COMPLIANCE_TARGET,
            "alcanza_meta_aspiracional": int(fraction["media"] >= COMPLIANCE_TARGET) if joint else None,
            "ambas_medias_cumplen": int(
                mean(row["extra_min"] for row in group) <= EXTRA_LIMIT_MIN
                and mean(row["fraccion_pendiente_cierre"] for row in eligible) <= PENDING_LIMIT
            ) if eligible else None,
        })
    return results


def sensitivity(days: list[dict]) -> list[dict]:
    rows = []
    variations = (
        ("base", 0), ("precios", -PRICE_VARIATION), ("precios", PRICE_VARIATION),
        ("labor", -LABOR_VARIATION), ("labor", LABOR_VARIATION),
        ("materiales", -MATERIAL_VARIATION), ("materiales", MATERIAL_VARIATION),
    )
    for policy, suffix in (("activo", ""), ("presencia", "_presencia")):
        overtime_key = f"costos_extra{suffix}_clp"
        margin_key = f"margen_operacional{suffix}_clp"
        for assumption, change in variations:
            incomes_and_margins = []
            for day in days:
                income = day["ingresos_clp"] * (1 + change * (assumption == "precios"))
                driver = {
                    "base": 0, "precios": day["ingresos_clp"],
                    "labor": -day["costos_personal_clp"] - day[overtime_key], "materiales": -day["costos_variables_clp"],
                }[assumption]
                incomes_and_margins.append((income, day[margin_key] + change * driver))
            base = {
                day["semilla"]: margin
                for day, (_, margin) in zip(days, incomes_and_margins, strict=True) if day["escenario"] == "E0"
            }
            for day, (income, margin) in zip(days, incomes_and_margins, strict=True):
                rows.append({
                    "escenario": day["escenario"], "factor": day["factor"],
                    "politica": policy, "supuesto": assumption, "variacion": change,
                    "margen_operacional_clp": margin, "delta_margen_vs_E0_clp": margin - base[day["semilla"]],
                    "fraccion_margen": margin / income if income else None, "margen_negativo": int(margin < 0),
                })
    return aggregate(rows, ("escenario", "factor", "politica", "supuesto", "variacion"), ("margen_negativo",))


def implementation_thresholds(days: list[dict]) -> list[dict]:
    base = {row["semilla"]: row for row in days if row["escenario"] == "E0"}
    improvement_codes = {scenario.code for scenario in IMPROVEMENT_SCENARIOS}
    rows = []
    for day in days:
        if day["escenario"] not in improvement_codes:
            continue
        budget = day["costos_implementacion_total_clp"]
        for policy, suffix in (("activo", ""), ("presencia", "_presencia")):
            margin_key = f"margen_operacional{suffix}_clp"
            rows.append({
                "escenario": day["escenario"], "factor": day["factor"], "politica": policy,
                "costo_implementacion_supuesto_clp": budget,
                "umbral_incremental_clp": day[margin_key] - base[day["semilla"]][margin_key] + budget,
            })
    return aggregate(rows, ("escenario", "factor", "politica"))


def nominal_capacity(base: Workshop) -> list[dict]:
    repairs = sum(kind.share * mean(kind.repair) for kind in base.classes)
    visits = (1, 1, 1 / (1 - base.rework_probability), 1 / (1 - base.rework_probability))
    service = (mean(base.reception), mean(base.diagnosis), repairs, mean(base.quality))
    return [
        {
            "estacion": station,
            "servidores": count,
            "servicio_medio_por_visita_min": minutes,
            "visitas_esperadas_por_vehiculo": frequency,
            "capacidad_nominal_vehiculos_h": 60 * count / (minutes * frequency),
            "factor_equilibrio_trabajo": base.close_min * count / (base.expected_demand * minutes * frequency)
            if base.expected_demand else None,
        }
        for station, count, minutes, frequency in zip(STATIONS, base.servers, service, visits, strict=True)
    ]


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_experiments(base: Workshop, replicas: int, master_seed: int, output: Path) -> tuple[list, list, list]:
    scenarios = (BASE, *LOAD, *IMPROVEMENT_SCENARIOS)
    seeds = replica_seeds(master_seed, replicas)
    days, stations = simulate_scenarios(base, scenarios, seeds)
    daily_summary = aggregate(days, ("escenario", "factor"), ("margen_negativo_activo", "margen_negativo_presencia"))
    station_summary = aggregate(stations, ("escenario", "factor", "estacion"))
    output.mkdir(parents=True, exist_ok=True)
    compliance = operational_compliance(days)
    for name, rows in (
        ("replicas", days), ("replicas_estaciones", stations), ("resumen", daily_summary),
        ("resumen_estaciones", station_summary), ("diferencias_pareadas_vs_E0", paired_changes(days)),
        ("capacidad_nominal", nominal_capacity(base)), ("cumplimiento_metas", compliance),
    ):
        write_csv(output / f"{name}.csv", rows)

    if base.economics is not None:
        write_csv(output / "sensibilidad_economica.csv", sensitivity(days))
        write_csv(output / "umbral_mejoras.csv", implementation_thresholds(days))
    else:
        for filename in ("sensibilidad_economica.csv", "umbral_mejoras.csv"):
            (output / filename).unlink(missing_ok=True)

    manifest = {
        "replicas_por_escenario": replicas,
        "semilla_maestra": master_seed,
        "python": platform.python_version(),
        "dependencias": {name: version(name) for name in ("ciw", "numpy", "scipy", "matplotlib")},
        "economia": "supuestos ilustrativos pendientes de validación" if base.economics else "desactivada",
        "tarifas_extra_clp_h": base.economics.overtime_rates_clp_h(base.close_min) if base.economics else None,
        "gasto_operacional_diario_clp": base.economics.operating_cost_clp if base.economics else None,
        "metas": {"extra_min_maximo": EXTRA_LIMIT_MIN, "fraccion_pendiente_maxima": PENDING_LIMIT,
                  "cumplimiento_conjunto_aspiracional": COMPLIANCE_TARGET},
        "sensibilidad": {"precios": PRICE_VARIATION, "labor": LABOR_VARIATION, "materiales": MATERIAL_VARIATION},
        "configuracion_base": asdict(base),
        "escenarios": [asdict(scenario) for scenario in scenarios],
    }
    (output / "configuracion_ejecutada.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return daily_summary, station_summary, compliance
