import pandas as pd
from pathlib import Path

height_data = pd.read_csv(Path(__file__).with_name("Height.csv"))

print(height_data)

from scipy.stats import norm

# Z-N(0,1)
print("P(z<=0.47)=", norm.cdf(0.47))
print("P(z>=1.38)=P(z>1.38)=", 1 - norm.cdf(1.38))
print("or using Suvervival Function: P(z>1.38=", norm.sf(1.38))
print("P(0.71<z<1.28)=", norm.cdf(1.28) - norm.cdf(0.71))
print("Value of z at 75th percentile=", norm.ppf(0.75))

m = 50
std = 5
print("P(42<x<52)=", norm(m, std).cdf(52) - norm(m, std).cdf(42))


