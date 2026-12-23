# Normal Distribution

Python solutions for:

1. **Exercises for Section 4.5** from the textbook.
2. **Teacher-collected student height data**.

## Exercises for Section 4.5

### 1. Area under the standard normal curve

Find the area under the normal curve:

- **a.** To the right of $z=-0.85$
- **b.** Between $z=0.40$ and $z=1.30$
- **c.** Between $z=-0.30$ and $z=0.90$
- **d.** Outside $z=-1.50$ and $z=-0.45$

Here, "outside" means $Z<-1.50$ or $Z>-0.45$.

#### Answers

| Part | Area |
|---|---:|
| **a.** $P(Z>-0.85)$ | $0.802337$ |
| **b.** $P(0.40<Z<1.30)$ | $0.247778$ |
| **c.** $P(-0.30<Z<0.90)$ | $0.433851$ |
| **d.** $P(Z<-1.50\text{ or }Z>-0.45)$ | $0.740452$ |

```python
from scipy.stats import norm

print("a.", norm.sf(-0.85))
print("b.", norm.cdf(1.30) - norm.cdf(0.40))
print("c.", norm.cdf(0.90) - norm.cdf(-0.30))
print("d.", norm.cdf(-1.50) + norm.sf(-0.45))
```

### 2. Normal distribution

If $X\sim N(2,9)$, compute:

- **a.** $P(X\geq 2)$
- **b.** $P(1\leq X<7)$
- **c.** $P(-2.5\leq X<-1)$
- **d.** $P(-3\leq X-2<3)$

Because $N(2,9)$ has mean $\mu=2$ and standard deviation $\sigma=\sqrt{9}=3$:

#### Answers

| Part | Probability |
|---|---:|
| **a.** $P(X\geq 2)$ | $0.500000$ |
| **b.** $P(1\leq X<7)$ | $0.582768$ |
| **c.** $P(-2.5\leq X<-1)$ | $0.093980$ |
| **d.** $P(-3\leq X-2<3)$ | $0.682689$ |

For part **d.**:

$$
-3\leq X-2<3
\quad\Longrightarrow\quad
-1\leq X<5
$$

```python
from scipy.stats import norm

mean = 2
std = 3
distribution = norm(mean, std)

print("a.", distribution.sf(2))
print("b.", distribution.cdf(7) - distribution.cdf(1))
print("c.", distribution.cdf(-1) - distribution.cdf(-2.5))
print("d.", distribution.cdf(5) - distribution.cdf(-1))
```

## Teacher-Collected Student Height Data

The `Height.csv` file contains heights submitted by students through a teacher-created form.

| Column | Description |
|---|---|
| `Height(cm)` | Student height in centimeters |
| `Gender` | Student gender |

### Summary statistics

- Minimum: $153$ cm
- Maximum: $180$ cm
- Mean: $166.89$ cm
- Median: $169.00$ cm
- Standard deviation: $7.50$ cm

```python
import pandas as pd
import matplotlib.pyplot as plt

height_data = pd.read_csv("Height.csv")
heights = height_data["Height(cm)"]

print("Minimum:", heights.min())
print("Maximum:", heights.max())
print("Mean:", heights.mean())
print("Median:", heights.median())
print("Standard deviation:", heights.std())

plt.hist(heights, bins=10, edgecolor="black")
plt.title("Histogram of Student Heights")
plt.xlabel("Height (cm)")
plt.ylabel("Frequency")
plt.show()
```

## Normal Distribution Formulas

**Standardize a normal random variable**

$$
Z=\frac{X-\mu}{\sigma}
$$

For $X\sim N(\mu,\sigma^2)$:

- `norm(mean, std).cdf(x)` calculates $P(X\leq x)$.
- `norm(mean, std).sf(x)` calculates $P(X>x)$.
- `norm.ppf(p)` finds $x$ at percentile $p$.

## Run Locally

```bash
pip install pandas matplotlib scipy
python main.py
```
