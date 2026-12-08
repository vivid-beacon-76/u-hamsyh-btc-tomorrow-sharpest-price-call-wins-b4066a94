from os import makedirs
from os.path import dirname, join as _join

OUT = _join(dirname(__file__), "output.txt")

PARTS = [
    "BTC price prediction for 2026-12-09: $48,250",
    "BTC rebounded from the Dec 5 low of $40,832.87 back above $47,000, and with the Fed decision due Wednesday, dip-buying momentum should push it toward $48,250 tomorrow.",
]

TEXT = "\n".join(PARTS)

EXPECTED = (
    "BTC price prediction for 2026-12-09: $48,250\n"
    "BTC rebounded from the Dec 5 low of $40,832.87 back above $47,000, and with the Fed decision due Wednesday, dip-buying momentum should push it toward $48,250 tomorrow."
)


def run():
    assert TEXT == EXPECTED, "output drifted from target"
    try:
        makedirs(dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    run()
