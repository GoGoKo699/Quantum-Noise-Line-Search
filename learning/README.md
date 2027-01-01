# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

C. L. Degen, F. Reinhard, P. Cappellaro, [Quantum Sensing](https://arxiv.org/pdf/1611.02427v2) (1611.02427v2).

Read §§VI–VIII. The review uses a modulation function and the spectrum of a fluctuating field to describe coherence decay. In the matched experiment the modulation is cos(2πℓu) and θ is the instantaneous variance. The problem here compares adaptive schedules while permitting a more general operator in the lower bound.

## A first experiment

Suppose there are eight bins. A tuned qubit accumulates a Gaussian phase in one bin and exactly zero phase in the others. With perfect detection a single click identifies the line. With false clicks, deciding from the first click can select any of seven silent bins. A fixed scan can protect all comparisons with a longer exposure in each bin. Feedback instead allows a first pass that discards most silent bins and a second that revisits the few survivors. The proof has to explain why a coherent superposition of controls inside a shot cannot evade the cost of that first pass.

## From the example to the result

Use [M01–M11](milestones.md#background) to reconstruct the assumptions. Then follow [M12–M30](milestones.md#the-argument) through the following steps.

- [The operator-valued frequency budget and the detector floor](../science/budget.md)
- [How statistical evidence grows over batches](../science/limits.md)
- [Implementing matched filters and elimination](../science/filters.md)

The frequency stays fixed, the field amplitudes refresh independently, and only one noisy bit survives each shot. The rate measures interrogations under an ideal bounded envelope. It excludes pulse engineering and coherent storage across shots.
