import os
from decimal import Decimal, ROUND_HALF_UP

# Kraken SOLUSD, 2026-12-08: slide low 58.63, bounce high 60.64.
LOW = Decimal("58.63")
HIGH = Decimal("60.64")
# Half measured move under the low: the stop sweep target.
TARGET = (LOW - Decimal("0.5") * (HIGH - LOW)).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP
)

CALL = (
    f"SOL's low: ${TARGET:.2f} = 58.63 - 0.5*(60.64-58.63). "
    "The bounce was covering (21k vs 54k hourly volume), "
    "$60 failed twice, FOMC de-risking does the rest. "
    "Wrong above $60.64 hourly."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
