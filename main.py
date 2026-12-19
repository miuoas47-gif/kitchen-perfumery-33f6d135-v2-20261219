#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium notes."""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired-by Black Opium (30.0 g)

Tare a clean glass bottle on a 0.1 g kitchen scale; weigh:
- Perfumer's alcohol (high-proof ethanol): 25.5 g
- Coffee absolute: 1.2 g
- Vanilla absolute: 1.3 g
- Jasmine absolute: 0.6 g
- Orange blossom absolute: 0.5 g
- Pear accord: 0.4 g
- Pink pepper essential oil: 0.2 g
- Patchouli essential oil: 0.2 g
- Cedarwood essential oil: 0.1 g
Total: 30.0 g; fragrance materials are 4.5 g (15%).

Method: Add alcohol first. Using a fresh disposable pipette per material, weigh in absolutes/oils, swirling gently between additions. Cap, date-label, and macerate dark/cool 3 weeks, shaking gently daily in week 1. Cure 1 more week; coffee-filter into a clean spray bottle if cloudy.

Safety: Work ventilated, away from flame/heat; flammable. Avoid eyes. Patch-test finished perfume on inner elbow for 24 hours; stop if irritation occurs. Never use on broken skin; keep from children.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
