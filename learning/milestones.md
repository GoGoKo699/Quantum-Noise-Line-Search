# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first 11 milestones build the concepts needed to state the experiment. The next 19 connect the construction and its limits. Within each phase the order follows the argument. The prerequisite column points to the previous step of that reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | Which parameter stays fixed? | Identify the unknown frequency across independent field realizations. | Start | [Experiment and theorem](../science/README.md) |
| M02 | What is refreshed? | Distinguish the two new random quadratures from a persistent sinusoid. | M01 | [Experiment and theorem](../science/README.md) |
| M03 | What does one unit of time mean? | Normalize field strength and frequency by the interrogation window. | M02 | [Experiment and theorem](../science/README.md) |
| M04 | What control is available? | Interpret the bounded Hermitian coupling in the interaction picture. | M03 | [Experiment and theorem](../science/README.md) |
| M05 | Where can information leave the sensor? | Separate arbitrary internal operations from the one-bit output. | M04 | [Experiment and theorem](../science/README.md) |
| M06 | What does a detector flip change? | Find the probability floor of each recorded outcome. | M05 | [Experiment and theorem](../science/README.md) |
| M07 | How is feedback counted? | Distinguish a fixed list of filters from a new list chosen after a record. | M06 | [Experiment and theorem](../science/README.md) |
| M08 | What does a tuned qubit accumulate? | Project a field onto its cosine quadrature and follow the relative phase. | M07 | [Filters](../science/filters.md) |
| M09 | Why does the mean signal survive? | Convert zero-mean phase noise to a decay of mean contrast. | M08 | [Filters](../science/filters.md) |
| M10 | What does a false click cost? | Compare a silent off-bin measurement with a positive background. | M09 | [Filters](../science/filters.md) |
| M11 | Which resources define the task? | State a worst-case shot budget with specified success and reset rules. | M10 | [Experiment and theorem](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M12 | Can a control cover many frequencies? | Track Hilbert-space amplitudes across a set of orthogonal oscillations. | M11 | [Budget](../science/budget.md) |
| M13 | Why expand at the lower endpoint? | Keep the unknown evolution outside a common first-order integrand. | M12 | [Budget](../science/budget.md) |
| M14 | How do truncated integrals stay bounded? | Apply Bessel to a cut-off vector in a fixed unit interval. | M13 | [Budget](../science/budget.md) |
| M15 | Why does noncommutation require another term? | Bound a time-ordered remainder without exchanging operator order. | M14 | [Budget](../science/budget.md) |
| M16 | What does zero mean remove? | Cancel the first-order displacement only after averaging amplitudes. | M15 | [Budget](../science/budget.md) |
| M17 | How does a state norm control reading a bit? | Use square roots of measurement effects and reverse triangle inequality. | M16 | [Budget](../science/budget.md) |
| M18 | When does the floor change the exponent? | Compare a squared probability shift to the detector’s null variance. | M17 | [Budget](../science/budget.md) |
| M19 | Where does the extra logarithm arise? | Bound forward KL by a likelihood factor times Hellinger distance. | M18 | [Budget](../science/budget.md) |
| M20 | How do adaptive records compose? | Expand affinity as a sum over conditional designs on a transcript tree. | M19 | [Limits](../science/limits.md) |
| M21 | Why stop at a likelihood threshold? | Replace geometric reach weights with a constant times null mass. | M20 | [Limits](../science/limits.md) |
| M22 | How is a singular event treated? | Charge the probability of crossing to the stopped squared distance. | M21 | [Limits](../science/limits.md) |
| M23 | How does guessing require separation? | Compare the null output probability of each name with worst-case success. | M22 | [Limits](../science/limits.md) |
| M24 | Why does one fixed batch have a shared budget? | Sum conditional divergences before receiving any within-batch data. | M23 | [Limits](../science/limits.md) |
| M25 | How can true-bin evidence grow? | Use a likelihood cutoff and null averaging to bound the next increment. | M24 | [Limits](../science/limits.md) |
| M26 | Why do iterated logarithms appear? | Invert a bounded number of exponential growth steps. | M25 | [Limits](../science/limits.md) |
| M27 | Which error deserves stronger suppression? | Derive separate true rejection and false survival exponents. | M26 | [Filters](../science/filters.md) |
| M28 | How does one reserve later shots? | Limit survivors deterministically and bound overflows by Markov. | M27 | [Filters](../science/filters.md) |
| M29 | What if feedback is unrestricted? | Trade increasing per-bin repetitions for a shrinking active set. | M28 | [Filters](../science/filters.md) |
| M30 | When is adaptation worth paying for? | Reconcile the detector floor, refresh model and fixed-batch cost law. | M29 | [Experiment and theorem](../science/README.md) |
