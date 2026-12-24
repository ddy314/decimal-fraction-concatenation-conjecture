"""Generate the continuous window certificate, rejecting any uncovered gap."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "checks" / "ray24"))

from window_gap import Pari, certify


def run(e):
    pari = Pari()
    pari.allocatemem(max(128_000_000, e*160), silent=True)
    return (e, *certify(e, pari))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--through", type=int, default=2_000_000)
    args = parser.parse_args()
    centres = []
    e = 232000
    while True:
        centres.append(e)
        if e+e//31 >= args.through:
            break
        e = e*1067//1000
    end = 225000
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for e, lo, hi in pool.map(run, centres):
            if not lo <= end+1 <= hi:
                raise ArithmeticError(f"gap or redundant interval after {end}")
            print(e, lo, hi, flush=True)
            end = hi
    if end < args.through:
        raise ArithmeticError(f"certificate ends at {end}")


if __name__ == "__main__":
    main()
