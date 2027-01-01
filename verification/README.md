# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root with Python 3.10 or newer using the standard library. No network, external data or random seed is required.

```bash
python3 verification/check.py
```

The script samples integer-cycle filters on a fine grid and checks both quadrature responses. It integrates the Born click probability numerically over the Gaussian field, then constructs finite adaptive trees to compare direct Hellinger distance with the conditional affinity sum and stopped experiment.

## Expected output

```text
144 filter pairs and 9 Gaussian click rates passed
Adaptive affinity and stopped-law checks passed
```

The integration uses a step of 0.002 on [−10,10]. The tests use absolute tolerance 10⁻¹² and include a zero false-click probability. These finite checks test normalizations and stopping identities. The general lower bounds and asymptotic shot orders are analytical.
