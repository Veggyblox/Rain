import scipy.stats as stats

mu = 10

prob_12_or_more = 1 - stats.poisson.cdf(11, mu)

prob_12_to_18 = stats.poisson.cdf(18, mu) - stats.poisson.cdf(11, mu)

print("--- Rain Expectations: Poisson Distribution Results ---")
print(f"1. Probability of 12 or more days of rain: {prob_12_or_more:.4f} ({prob_12_or_more * 100:.2f}%)")
print(f"2. Probability of between 12 and 18 days of rain: {prob_12_to_18:.4f} ({prob_12_to_18 * 100:.2f}%)")
