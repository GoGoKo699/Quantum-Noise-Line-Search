# A fresh line in every shot

[Frequency budget](budget.md) · [Search lower bounds](limits.md) · [Control and feedback](filters.md) · [Overview](../README.md)

## What remains fixed

An unknown index j in 1,…,M is shared by all shots, with M ≥ 2. In each shot of duration one the signal is

> √θ [A cos(2πju) + B sin(2πju)], 0 ≤ u ≤ 1.

A and B are independent standard normal variables refreshed between shots. The instantaneous field variance is the known 0 < θ ≤ 1. Units absorb the maximum coupling and interrogation time. Candidate frequencies are positive integer cycles per shot. There is exactly one active line. Name its index with probability at least 2/3 for **every** j.

Within each shot the signal multiplies an arbitrary known Hermitian operator V(u) of norm at most one. Work in the interaction picture of any known controls. Allow arbitrary finite ancillas, state preparation and a final two-outcome measurement. Piecewise continuous controls suffice. The recorded bit is flipped independently with known probability 0 ≤ q ≤ 1/4. Only this bit may leave the shot. All quantum systems reset. There is no amplitude record, shared coherent memory or extra detector output. External random seeds independent of the unknown line are free.

A batch fixes all its shots before seeing any of their outcomes. Between batches the previous record is available. We charge the worst-case number of shots, so a rare record cannot trigger an unlimited acquisition.

## The joint law

Define

- C = (q+θ)/θ², the cost of checking one bin.
- H = 1 + log(1+θ/q) if q > 0, and H = ∞ if q = 0.
- L(1,M) = max(1, log M), and L(i+1,M) = max(1, log L(i,M)). Logs are natural.

For each **fixed** positive number b of batches, the minimax shot count has order

> M C max(1, L(b,M)/H).

Constants may depend on b. With unrestricted classical feedback the order is M C with universal constants. There is no assertion that the fixed-b constants are uniform in b. The bounds concern one-bit readout and fresh fluctuations. They do not constrain coherent interrogation of a persistent deterministic tone over many periods.

| Detector | One batch | Unrestricted feedback |
| --- | --- | --- |
| Perfect, q = 0 | order M/θ | order M/θ |
| Fixed positive q, small θ | order M log(M)/θ² | order M/θ² |
| q = θ/M for M ≥ 4 | order M/θ | order M/θ |

At a perfect detector, an off-bin test never clicks. At a fixed noise floor, a false positive can win a scan over many bins. Intermediate q changes the evidence per rare click, producing the factor H even when C is already near 1/θ.

The [control budget](budget.md) rules out escaping this law by listening to many bins with a noncommuting quantum control. The [statistical argument](limits.md) limits feedback with those budgets. A [single-qubit protocol](filters.md) attains both rates.
