# Inferential Statistics — Notes & Excel Formulas

## What Is Inferential Statistics?

Inferential statistics uses a **sample** to make conclusions about a larger **population**.

For example:

- **Sample:** Delivery times from 50 recent orders
- **Population:** Delivery times for all orders
- **Question:** Is the average delivery time significantly different from 3 days?

The goal is to determine whether an observed result is likely caused by:

1. A real pattern in the population, or
2. Random variation in the sample

---

## Hypothesis Testing Framework

Hypothesis testing provides a structured way to make a decision using data.

### 1. State the hypotheses

**H₀ — Null Hypothesis**

The null hypothesis represents the default assumption.

Examples:

- The average delivery time is 3 days.
- The average spending of two customer groups is equal.
- The average sales are equal across all regions.

**H₁ — Alternative Hypothesis**

The alternative hypothesis represents what we want to investigate.

Examples:

- The average delivery time is not 3 days.
- The two customer groups have different average spending.
- At least one region has a different average sales value.

### 2. Choose a significance level

The significance level, **α**, is the maximum probability of rejecting a true null hypothesis.

Most business analyses use:

```text
α = 0.05
```

This means there is a 5% risk of concluding that a difference exists when it does not.

### 3. Calculate a test statistic

The test statistic measures how far the observed result is from the expected result under H₀.

Common test statistics are:

- **Z:** For Z-tests
- **t:** For T-tests
- **F:** For ANOVA

### 4. Calculate the p-value

The p-value is the probability of observing a result at least as extreme as the current result, assuming H₀ is true.

A small p-value means the observed result is unlikely under H₀.

### 5. Make a decision

```text
If p-value < α, reject H₀
If p-value ≥ α, fail to reject H₀
```

“Fail to reject H₀” does **not** prove that H₀ is true. It means the available evidence is not strong enough to reject it.

---

## Type I and Type II Errors

| Decision | H₀ Is True | H₀ Is False |
|---|---|---|
| Reject H₀ | Type I error — false positive | Correct decision |
| Fail to reject H₀ | Correct decision | Type II error — false negative |

### Type I Error

We conclude that a difference exists when it does not.

Example: A campaign is considered effective, but its increase in sales happened only by chance.

### Type II Error

We conclude that no difference exists when a real difference exists.

Example: A useful campaign is considered ineffective because the sample was too small.

---

## Z-scores

A Z-score shows how many standard deviations an observation is from the mean.

```excel
=STANDARDIZE(x, mean, standard_deviation)
```

Manual calculation:

```excel
=(A2 - AVERAGE(A:A)) / STDEV.S(A:A)
```

A Z-score of:

- `0` is equal to the mean
- `2` is two standard deviations above the mean
- `-2` is two standard deviations below the mean

### Find a two-tailed p-value from a Z-score

```excel
=2*(1-NORM.S.DIST(ABS(z_score),TRUE))
```

### Example

A company expects average monthly sales of ₹50,000.

The sample has:

- Sample mean: ₹53,000
- Standard deviation: ₹8,000
- Sample size: 40

Calculate the Z-statistic:

```text
Z = (53,000 - 50,000) / (8,000 / √40)
Z = 2.37
```

The two-tailed p-value is approximately `0.018`.

Because `0.018 < 0.05`, reject H₀.

**Business conclusion:** The sample provides strong evidence that average sales are significantly different from ₹50,000.

---

## T-tests

Use a T-test when the population standard deviation is unknown and you estimate it from a sample.

A T-test is especially useful for small samples, but it can also be used with larger samples.

### T-test vs Z-test

| | T-test | Z-test |
|---|---|---|
| Population standard deviation | Unknown | Known |
| Sample size | Any appropriate sample size | Usually used with larger samples |
| Distribution | Student’s t-distribution | Standard normal distribution |

The rule “T-test for n < 30” is a useful shortcut, but the real issue is whether the population standard deviation is known and whether the test assumptions are satisfied.

### Excel T.TEST Function

```excel
=T.TEST(array1,array2,tails,type)
```

Arguments:

- `tails = 1`: One-tailed test
- `tails = 2`: Two-tailed test
- `type = 1`: Paired samples
- `type = 2`: Independent samples with equal variances
- `type = 3`: Independent samples with unequal variances

### One-sample T-test

Use this when comparing a sample mean with a known target.

```text
t = (sample_mean - hypothesized_mean) / (sample_standard_deviation / √n)
```

Excel:

```excel
=T.DIST.2T(ABS(t),n-1)
```

### Two-sample T-test using Data Analysis ToolPak

1. Go to **Data → Data Analysis**
2. Select **t-Test: Two-Sample Assuming Unequal Variances**
3. Enter the two data ranges
4. Set the hypothesized mean difference to `0`
5. Set alpha to `0.05`
6. Review the p-value

Use unequal variances unless you have evidence that the two population variances are equal.

---

## ANOVA — Analysis of Variance

ANOVA compares the means of **three or more groups**.

Example:

- Region 1 average sales
- Region 2 average sales
- Region 3 average sales
- Region 4 average sales

### Hypotheses

**H₀:** All group means are equal.

**H₁:** At least one group mean is different.

### Run One-Way ANOVA

1. Go to **Data → Data Analysis**
2. Select **ANOVA: Single Factor**
3. Enter all groups in adjacent columns
4. Set alpha to `0.05`
5. Review the output

### Interpreting ANOVA output

| Output | Meaning |
|---|---|
| F statistic | Ratio of variation between groups to variation within groups |
| P-value | Probability of obtaining the observed F statistic when H₀ is true |
| F critical | Critical value used for the rejection decision |

If `p-value < 0.05`, reject H₀.

This means at least one group mean differs, but ANOVA does **not** identify which group is different.

To identify the differing groups, perform a suitable post-hoc test such as Tukey’s HSD.

---

## Business Examples

### Example 1 — T-test

**Question:** Do customers in Mumbai and Delhi have different average order values?

- H₀: The average order values are equal.
- H₁: The average order values are different.
- Test: Two-sample T-test
- Decision: If `p < 0.05`, reject H₀.

**Business conclusion:** There is evidence that the cities have different average order values. Pricing or promotion strategies may need to be evaluated separately.

### Example 2 — ANOVA

**Question:** Does customer satisfaction differ across four product categories?

- H₀: All four category means are equal.
- H₁: At least one category mean is different.
- Test: One-Way ANOVA
- Decision: If `p < 0.05`, reject H₀.

**Business conclusion:** Satisfaction differs somewhere among the categories. A post-hoc test is needed to identify which categories differ.

---

## Practice Exercises

1. Calculate Z-scores for a dataset and identify values with `|Z| > 2`.
2. Use a one-sample T-test to determine whether average delivery time differs from 3 days.
3. Use a two-sample T-test to determine whether male and female customers have the same average spending.
4. Use ANOVA to determine whether four sales teams have the same average monthly revenue.
5. For every test, record:
   - H₀
   - H₁
   - Test used
   - p-value
   - Decision
   - Business recommendation
