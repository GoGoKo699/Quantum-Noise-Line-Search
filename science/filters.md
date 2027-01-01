# One qubit and a shrinking candidate set

[Model](README.md) · [Converse](limits.md)

## A single-bin test

To test bin ℓ prepare the positive X eigenstate and use V(u) = Z cos(2πℓu). This bounded envelope is allowed directly in the model. Read out in the X basis and call the negative outcome a click. Fourier orthogonality cancels every other line exactly. In the matching bin the integrated Hamiltonian is Z√θ A/2, so the mean X signal is exp(−θ/2).

Including detector errors the click probabilities are q off target and q+Δ on target, with

> Δ = (1−2q)(1−exp(−θ/2))/2.

Throughout the parameter range Δ lies between positive constants times θ. Test using n independent shots and keep a bin if its click fraction reaches q+Δ/2. The true bin is discarded with probability at most exp(−c n/C) and a false bin survives with probability at most exp(−c n H/C) when q > 0. At q = 0 false bins never survive.

For the first estimate use the lower-tail Bernoulli Chernoff bound with exponent at least nΔ²/[8(q+Δ)]. For the second, set t = Δ/2. The Bernoulli upper-tail exponent per shot is at least (q+t)log(1+t/q)−t by the Poisson moment bound. Its integral representation ∫₀ᵗ log(1+u/q) du gives at least (t/2)log(1+t/(2q)). This is bounded below by c H/C in both t ≤ q and t ≥ q. At zero floor, one scan of order C shots per bin suffices.

## Fixed b

Prove an upper bound for size M and b batches allowing any fixed target failure α below 1/2. Constants may depend on α and b. For one batch use order C max(1,L(1,M)/H) shots per bin, with the constant large enough for a union bound on false positives and true rejection.

For b ≥ 2 put r = L(b−1,M). Use order C max(1,L(b,M)/H) shots per bin in the first batch. Choose a constant so that true rejection has probability at most α/3 and each false survival has probability at most α/(3r). This is possible because L(b,M) ≥ log r. Abort on more than 1+⌈M/r⌉ survivors. Markov bounds this event by α/3.

With fresh shots, solve the survivor problem in b−1 batches with error α/3. Its size is at most 3M/r and at most M. Its further cost is bounded by a constant times

> (M/r) C max(1,r/H) ≤ M C.

If there are zero survivors return any index and if there is one return it. This proves the induction without an expected-budget loophole.

## Many feedback steps

Start with all M bins. At stage i starting at one, use order C(i+1) shots per remaining bin to make both individual errors at most 2^(−i)/20. Abort if the survivor count exceeds the ceiling of half the current count. While at least two bins remain, overflow requires at least half the current count in false survivors. Its probability is at most twice the individual error by Markov. Summing true losses and overflows costs less than 1/3 in total. The size contracts geometrically, and summing (i+1)⌈M/2^(i−1)⌉ up to the last active stage costs order M. Thus the total cap is order M C.

These protocols require accurate frequency-selective envelopes, reset and independent noise samples. Synthesis bandwidth, frequency mismatch and drift across shots are distinct experimental costs. The number of independently refreshed unit-time interrogations is the resource measured here.
