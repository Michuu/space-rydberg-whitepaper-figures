"""Shared paths and helpers for the figure scripts."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_IN = ROOT / "data" / "input"
DATA_OUT = ROOT / "data" / "output"
FIGURES = ROOT / "figures"
BBL = ROOT / "output.bbl"


def parse_bbl(bbl_path=BBL):
    """Map {bibkey: number} from a .bbl file, in \\bibitem order.

    Supports both \\bibitem{key} and \\bibitem[...]{key}.
    """
    content = Path(bbl_path).read_text(encoding="utf-8")
    matches = re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", content)
    return {key.strip(): i + 1 for i, key in enumerate(matches)}


def replace_refkeys_with_numbers(label, ref_map):
    """Replace [bibkey] in a label with [number]; unknown keys are kept."""

    def repl(match):
        key = match.group(1).strip()
        return f"[{ref_map[key]}]" if key in ref_map else f"[{key}]"

    return re.sub(r"\[([^\]]+)\]", repl, label)


def write_csv(df, name):
    """Write a data frame to data/output as plain CSV (columns in DATA.md)."""
    DATA_OUT.mkdir(parents=True, exist_ok=True)
    path = DATA_OUT / name
    df.to_csv(path, index=False, lineterminator="\n")
    print(f"wrote {path.relative_to(ROOT)}")
    return path
