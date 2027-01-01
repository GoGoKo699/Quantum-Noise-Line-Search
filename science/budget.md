# What one controlled shot learns across the spectrum

[Experiment](README.md) · [Search limits](limits.md)

Fix a design, conditional on any earlier record. Write Pⱼ for its recorded bit law under bin j and P₀ for the zero-field law. Use squared Hellinger distance h²(P,Q) = ∑ (√P−√Q)². We prove, with universal constants,

> ∑ⱼ h²(Pⱼ,P₀) ≤ c/C, and for q > 0, ∑ⱼ D(Pⱼ‖P₀) ≤ c H/C.

The null is a reference distribution. The task does not require recognizing it.

## A vector-valued Fourier estimate

Purify the initial state ψ and use the interaction picture. Fix A,B. Write xⱼ(u) = A cos(2πju)+B sin(2πju), R = √(A²+B²), and Uⱼ(v,u) for propagation. Differentiating the lower endpoint gives

> (Uⱼ(1,0)−I)ψ = −i√θ ∫₀¹ Uⱼ(1,u) xⱼ(u) V(u)ψ du.

Substitute the same identity for Uⱼ(1,u) once. The difference Δⱼ consists of a first-order term −i√θ Fⱼ(1) and a remainder

> −θ ∫₀¹ Uⱼ(1,v) xⱼ(v) V(v) Fⱼ(v) dv,

where Fⱼ(v) = ∫₀ᵛ xⱼ(u)V(u)ψ du. On [0,1], the functions xⱼ are mutually orthogonal with squared norm R²/2. Apply Bessel componentwise to the vector-valued function cut off at v. This gives ∑ⱼ ‖Fⱼ(v)‖² ≤ R²/2 for every v. Unitarity, |xⱼ| ≤ R and Cauchy–Schwarz in v give a squared-norm sum at most θ²R⁴/2 for the remainders.

Averaging over A,B, finite second and fourth moments give

> ∑ⱼ E‖Δⱼ‖² ≤ cθ, and ∑ⱼ ‖EΔⱼ‖² ≤ cθ².

The second inequality uses zero mean of the first-order term. There is no assumption that the entire propagator averages to identity.

## From state changes to one noisy bit

For a fixed realization, the vector of square roots of outcome probabilities consists of norms of the measurement square roots applied to the final state. The reverse triangle inequality and completeness bound its squared change by ‖Δⱼ‖². Joint convexity and the independent flip cannot increase this bound on average. Thus the Hellinger sum is O(θ).

For a one-bit effect F, let δⱼ be the difference of recorded positive probabilities. Expanding the expectation of F in ψ+Δⱼ gives

> |δⱼ| ≤ 2‖F E[Δⱼ]‖ + E‖Δⱼ‖².

Consequently ∑ⱼ δⱼ² ≤ cθ² by the two vector estimates, and each |δⱼ| ≤ cθ. If q ≥ θ the chi-square bound gives ∑ⱼ D(Pⱼ‖P₀) ≤ cθ²/q since each null bit probability is at least q. Squared Hellinger distance is at most KL.

For 0 < q < θ the likelihood ratio in either recorded outcome is at most 1+cθ/q. For 0 ≤ z ≤ B with B ≥ 1,

> z log z − z + 1 ≤ c(1+log B)(√z−1)².

The ratio after division by the square is continuous on [0,4] with a removable value at one. For z ≥ 4 the denominator is at least z/4. Averaging proves D ≤ c H h². Combined with the O(θ) bound, this proves both claims. At q = 0 only the Hellinger bound is needed.
