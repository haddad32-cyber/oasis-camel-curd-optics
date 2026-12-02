"""Paired mass accounting. Mass in kg, composition in kg/kg."""
import argparse
import json
import math
from pathlib import Path


def measured(value, maximum=None):
    if value is None:
        return None
    if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
        raise ValueError("Invalid measurement: " + repr(value))
    if maximum is not None and value > maximum:
        raise ValueError("Fraction exceeds 1")
    return value


def arm(record, limits):
    streams = [record.get(key, {}) for key in ("milk","cheese","whey")]
    masses = [measured(s.get("kg")) for s in streams]
    milk, cheese, whey = masses
    result, flags = {}, []
    water = measured(streams[1].get("moisture"), 1)
    texture = measured(record.get("texture_N"))
    target = limits["target_moisture"]
    if not 0 <= target < 1:
        raise ValueError("Invalid target moisture")
    result["fresh_kg_per_100kg"] = 100*cheese/milk if milk and cheese is not None else None
    result["adjusted_kg_per_100kg"] = (100*cheese*(1-water)/(milk*(1-target))
                                      if milk and None not in (cheese,water) else None)
    result["labour_min"] = measured(record.get("labour_min"))
    result["moisture"] = water
    result["texture_N"] = texture
    if water is None or abs(water-target) > limits["moisture_tolerance"]:
        flags.append("Moisture missing or outside range")
    if texture is None or not limits["texture_N"][0] <= texture <= limits["texture_N"][1]:
        flags.append("Texture missing or outside range")
    for s in streams:
        if sum(measured(s.get(k),1) or 0 for k in ("protein","fat","moisture")) > 1+1e-9:
            raise ValueError("Composition exceeds 1 kg/kg")
    for k in ("mass","protein","fat"):
        fractions = [1]*3 if k == "mass" else [s.get(k) for s in streams]
        incoming, retained, drained = [m*f if None not in (m,f) else None for m,f in zip(masses,fractions)]
        if k != "mass":
            result[k+"_recovery_pct"] = 100*retained/incoming if incoming and retained is not None else None
            result[k+"_retained_kg"] = retained
        residual = incoming-retained-drained if None not in (incoming,retained,drained) else None
        result[k+"_unaccounted_kg"] = residual
        if residual is None or not incoming:
            flags.append(k+" balance unavailable")
        elif abs(residual/incoming) > limits["closure_fraction"]+1e-9:
            flags.append(k+" balance outside tolerance")
    result["flags"] = flags
    return result


def compare(data):
    arms = {k:arm(data[k], data["limits"]) for k in ("usual","optical")}
    delta = {}
    for k in ("fresh_kg_per_100kg","adjusted_kg_per_100kg","protein_recovery_pct","fat_recovery_pct","labour_min"):
        a,b = [arms[name][k] for name in ("usual","optical")]
        delta[k] = b-a if None not in (a,b) else None
    return {"version":"1.0","source":data["source"],"pair":data["pair"],"arms":arms,
            "optical_minus_usual":delta,"recommendation":"Withheld",
            "reason":"One pair cannot establish repeatable benefit. Inspect quality and balance flags."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(json.loads(args.input.read_text(encoding="utf-8"))),indent=2,allow_nan=False))
