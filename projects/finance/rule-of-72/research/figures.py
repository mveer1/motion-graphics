"""Every figure in the rule-of-72 film. FV = P(1+r)^n, annual compounding; years = ln 2 / ln(1+r)."""
import math

P, N = 1000, 24
RATES = (3, 6, 12)

lines = ["# Rule of 72: figures (computed, annual compounding)", ""]
lines.append("## 72 / rate vs exact doubling time")
lines.append("| rate % | 72 / rate | exact years | 72 / rate error |")
lines.append("|---|---|---|---|")
for r in (2, 3, 4, 6, 8, 9, 12, 24):
    exact = math.log(2) / math.log(1 + r / 100)
    est = 72 / r
    lines.append(f"| {r} | {est:.2f} | {exact:.2f} | {100 * (est - exact) / exact:+.1f}% |")

lines += ["", f"## ${P:,} for {N} years", "| rate % | doublings (72 rule) | exact balance | rule balance (P x 2^k) | multiple of 3% |", "|---|---|---|---|---|"]
base = P * (1 + 3 / 100) ** N
for r in RATES:
    bal = P * (1 + r / 100) ** N
    k = N / (72 / r)
    lines.append(f"| {r} | {k:g} | ${bal:,.0f} | ${P * 2 ** k:,.0f} | {bal / base:.2f}x |")

lines += ["", "## Divisors of 72", "| n | 72 / n |", "|---|---|"]
for n in (2, 3, 4, 6, 8, 9, 12):
    assert 72 % n == 0
    lines.append(f"| {n} | {72 // n} |")
lines += ["", f"8% exact doubling time: {math.log(2) / math.log(1.08):.3f} years (72 / 8 = 9)"]
lines += [f"12% balance / 3% balance = {P * 1.12 ** N / (P * 1.03 ** N):.2f}x", f"Rate multiple 12 / 3 = {12 / 3:g}x"]
print("\n".join(lines))
