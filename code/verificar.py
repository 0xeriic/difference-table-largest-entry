from itertools import permutations
from math import comb, factorial
from pathlib import Path
from random import Random


def difference_rows(values):
    row = values
    while len(row) > 1:
        row = tuple(right - left for left, right in zip(row, row[1:]))
        yield row


def explicit_rows(values):
    for k in range(1, len(values)):
        coeff = [(-1) ** (k-j) * comb(k, j) for j in range(k+1)]
        yield tuple(sum(c * x for c, x in zip(coeff, values[i:]))
                    for i in range(len(values)-k))


def classify(values, cross_check=False):
    rows = list(difference_rows(values))
    if cross_check and rows != list(explicit_rows(values)):
        raise ArithmeticError(("difference rows disagree", values))
    apex = abs(rows[-1][0])
    penultimate = max(map(abs, rows[-2]))
    rival = max(max(map(abs, row)) for row in rows[:-1])
    return (int(apex > rival), int(apex == rival), int(apex < rival),
            int(penultimate <= apex < rival))


def tally(samples, cross_check=False):
    counts = [0, 0, 0, 0]
    for values in samples:
        for i, indicator in enumerate(classify(values, cross_check)):
            counts[i] += indicator
    return counts


def dot(left, right):
    if len(left) != len(right):
        raise ValueError("incompatible dimensions")
    return sum(a*b for a, b in zip(left, right))


def check_identities():
    for n in range(3, 81):
        k = n-2
        base = [(-1)**j * comb(k, j) for j in range(k+1)]
        left, right = base + [0], [0] + [-v for v in base]
        apex = [x+y for x, y in zip(left, right)]
        slope = [x-y for x, y in zip(left, right)]
        if apex != [(-1)**j * comb(n-1, j) for j in range(n)]:
            raise ArithmeticError(("apex", n))
        if sum(apex) or sum(slope) or dot(apex, slope):
            raise ArithmeticError(("orthogonality", n))
        if dot(apex, apex) != comb(2*n-2, n-1):
            raise ArithmeticError(("apex norm", n))
        if (2*n-3) * dot(slope, slope) != dot(apex, apex):
            raise ArithmeticError(("slope norm", n))
    for k in range(1, 81):
        w = [0, 0] + [comb(k, j) for j in range(k+1)] + [0, 0]
        curvature = [a-2*b+c for a, b, c in zip(w, w[1:], w[2:])]
        if (k+1)*(k+2)*dot(curvature, curvature) != 12*comb(2*k, k):
            raise ArithmeticError(("curvature norm", k))


def main():
    check_identities()
    lines = [
        "Only differences of positive order are included. All magnitudes are absolute.",
        "E = unique maximum at the apex; T = apex tied for maximum; B = apex beaten.",
        "D = subset of B in which the apex is at least as large as both penultimate entries.",
        "Exact checks: apex and slope identities for n=3..80; curvature norm for k=1..80.",
        "Two full-table constructions compared for each permutation at n=3..7.",
        "",
        "Exhaustive enumeration",
        "n permutations E T B D",
    ]
    for n in range(3, 10):
        counts = tally(permutations(range(1, n+1)), cross_check=(n <= 7))
        if sum(counts[:3]) != factorial(n):
            raise ArithmeticError(("partition", n))
        lines.append(" ".join(map(str, [n, factorial(n), *counts])))
    lines += ["", "Monte Carlo using Python random.Random(seed).sample on range(1,n+1)",
              "n samples seed E T B D"]
    for n in (20, 50, 100):
        seed, size = 20261201+n, 5000
        rng = Random(seed)
        samples = (rng.sample(range(1, n+1), n) for _ in range(size))
        counts = tally(samples)
        if sum(counts[:3]) != size:
            raise ArithmeticError(("sample partition", n))
        lines.append(" ".join(map(str, [n, size, seed, *counts])))
    output = "\n".join(lines) + "\n"
    Path(__file__).with_name("resultados.txt").write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
