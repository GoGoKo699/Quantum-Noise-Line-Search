# When does feedback help a qubit find a fluctuating line?

**The detector error floor controls the value of feedback.** One frequency among M candidates is present. Every shot draws fresh Gaussian sine and cosine amplitudes, couples through a bounded operator and returns a single bit flipped with probability q.

Write θ for the field variance during a unit shot. Let C = (q+θ)/θ² and H = 1+log(1+θ/q), with H infinite at zero detector error. Let L(b,M) denote the b-fold logarithm clipped below at one at each step.

| Acquisition | Worst-case shots to identify the line |
| --- | --- |
| One fixed batch | Θ(M C max(1, log(M)/H)) |
| Fixed b batches | Θᵦ(M C max(1, L(b,M)/H)) |
| Unrestricted feedback | Θ(M C) |

At a perfect detector even one batch is optimal in order. With fixed positive detector error and weak signals, feedback saves a logarithm. A single qubit with matched filters attains the rates. The lower bounds allow arbitrary noncommuting control and finite auxiliary systems inside a shot.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [The operator-valued frequency budget and the detector floor](science/budget.md)
- [How statistical evidence grows over batches](science/limits.md)
- [Implementing matched filters and elimination](science/filters.md)

## Scope

The frequency stays fixed, the field amplitudes refresh independently, and only one noisy bit survives each shot. The rate measures interrogations under an ideal bounded envelope. It excludes pulse engineering and coherent storage across shots.

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
