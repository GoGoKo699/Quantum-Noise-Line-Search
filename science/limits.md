# How many bins can survive a short record?

[Model](README.md) · [One-shot inequalities](budget.md) · [Protocol](filters.md)

Let T be a deterministic cap on shots. Include all algorithmic randomness in an initial seed with the same law in every experiment. Unused shots can be padded with zero interaction. Denote transcript laws by Qⱼ and Q₀. We use the uniform conditional bounds proved in [the shot analysis](budget.md).

## A bound for any number of feedback steps

For each j, stop both experiments the first time the likelihood ratio of j to null exceeds four, including any transition from zero null support to positive alternative support. Call the stopped laws Rⱼ and R₀,ⱼ. This pair-specific stopping rule is used only in the argument.

Expanding the Hellinger affinity through the transcript tree gives the stopped squared distance as the sum over active nodes of their conditional squared distances weighted by the geometric mean of their two reach probabilities. Before stopping this weight is at most twice the null reach probability. Thus

> ∑ⱼ h²(Rⱼ,R₀,ⱼ) ≤ c T/C.

This expansion applies at q = 0 because singular outcomes contribute zero affinity. At the stopping leaves the null mass is at most one quarter the alternative mass. Their total alternative probability is therefore at most four times the stopped squared distance, by the definition of h². Continuing after these leaves can increase the squared distance by at most the sum of their masses. Hence ∑ⱼ h²(Qⱼ,Q₀) ≤ c′ T/C.

Under the null at most one output index has probability greater than 1/2. For each remaining index its success probability under the corresponding alternative exceeds its null probability by at least 1/6. Total variation is at most h, so T ≥ c″ M C.

## A bound for b batches

Assume q > 0. Let J be uniform on the M bins and draw the transcript under Qⱼ conditional on J=j. Let Zᵢ be the log likelihood ratio of the true bin to null through batch i. The following induction bounds its growth on a set of probability at least 1−2iη, with η = 1/(24b).

Start with u₀ = 0. Given a pre-batch history, let dⱼ be the KL divergence of the next batch under bin j relative to null. Conditional independence for the chosen fixed designs gives ∑ⱼ dⱼ ≤ c T H/C. On histories with Zᵢ ≤ uᵢ, changing to null costs a factor at most exp(uᵢ). Hence the probability of those histories with

> dⱼ > c T H exp(uᵢ)/(M C η)

for the true index is at most η. This is Markov after averaging over the uniform independent index under the null.

Conditional on the history and true index, the next log likelihood increment W has mean dⱼ. Its negative part has expectation at most one since E exp(−W) = 1. Consequently W ≤ (dⱼ+1)/η except on conditional probability at most η. A valid next bound is

> u(i+1) = uᵢ + 1/η + c T H exp(uᵢ)/(M C η²).

On the final good set, success probability including the set indicator is at most exp(uᵦ)/M by another change to the null. Total success 2/3 thus requires uᵦ ≥ log(M/2).

To invert the recurrence put x = 1 + T H/(M C). We have u₁ ≤ cᵦ x and u(i+1) ≤ cᵦ x exp(uᵢ) for uᵢ ≥ 0. By induction uᵦ is bounded by b−1 nested exponentials of Kᵦ x. At each step increasing the inner constant absorbs log(cᵦ x), since the derivative of any nonnegative exponential iterate is at least one. The earlier lower bound T ≥ c M C makes x at most a constant times T H/(M C). Taking b−1 logarithms for large M gives the claimed L(b,M) factor. Bounded M is covered by the first bound. No KL argument is needed when q = 0.
