"""Independent replay of the old range with a small direct check and interval witnesses."""
from concurrent.futures import ProcessPoolExecutor
from run_windows import run
from first_pair import check_block, check_branch, Pari
from collections import Counter
from sympy.ntheory.residue_ntheory import sqrt_mod
from gmpy2 import mpz


def small():
    if not __debug__:
        raise ValueError("assertions must be enabled")
    # The truncated lifting formula in first_pair needs E >= 9.
    counts = Counter()
    pari = Pari()
    for e in range(3, 9):
        z = 10**e
        D = 20*z**3
        roots = {r % D for r in sqrt_mod(2639*z*z//4-31, 2*D, all_roots=True)}
        assert len(roots) == 4
        for r in roots:
            t = (r+30*z)*pow(31, -1, D) % D
            check_branch(e, mpz(z), mpz(t), pari, counts)
        counts["tested"] += 1
    counts.update(check_block((9, 2000, set())))
    assert counts["tested"] == 1998
    return counts


def main():
    import sys
    print(small(), file=sys.stderr)
    centres = []
    e = 232000
    while e*100//106 > 2000:
        e = e*100//106
        centres.append(e)
    if centres[-1] > 2050:
        centres.append(2010)
    end = 2000
    with ProcessPoolExecutor(max_workers=6) as pool:
        for e, lo, hi in pool.map(run, reversed(centres)):
            if not lo <= end+1:
                raise ArithmeticError(f"gap after {end}")
            print(e, lo, hi, flush=True)
            end = max(end, hi)
    if end < 224271:
        raise ArithmeticError(f"first interval starts beyond {end}")


if __name__ == "__main__":
    main()
