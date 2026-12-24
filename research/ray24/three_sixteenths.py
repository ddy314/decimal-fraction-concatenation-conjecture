"""Check the 3/16 bound at the first centres of the geometric progression."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor

from run_windows import Pari, certify


def run(e):
    pari = Pari()
    pari.allocatemem(max(128_000_000, e*160), silent=True)
    return (e, *certify(e, pari, check_dual=True))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--count", type=int, default=8)
    args = parser.parse_args()
    centres = []
    e = 2_037_713
    for _ in range(args.count):
        centres.append(e)
        e = 102*e//100
    end = 2_037_712
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for e, lo, hi in pool.map(run, centres):
            if not lo <= e-e//100 <= end+1 or hi < e+e//100:
                raise ArithmeticError(f"gap after {end}")
            print(e, lo, hi, flush=True)
            end = max(end, hi)


if __name__ == "__main__":
    main()
