"""Creates SYNTHETIC bank card customers, with duplicates and missing values to clean."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42); n = 20000
d = pd.DataFrame({
    "customer_id": np.arange(100001, 100001 + n),
    "age": rng.integers(21, 70, n),
    "tenure_months": rng.integers(1, 121, n),
    "products": rng.integers(1, 5, n),
    "monthly_spend": rng.gamma(2, 9000, n).round(2),
    "txn_count": rng.poisson(18, n),
    "complaints": rng.poisson(0.3, n),
})
z = -1.2 - .012*d.tenure_months - .35*d.products - .06*d.txn_count + .9*d.complaints + 1.2
d["churned"] = rng.binomial(1, 1/(1+np.exp(-z)))
d.loc[rng.choice(n, 400, replace=False), "monthly_spend"] = np.nan
pd.concat([d, d.sample(200, random_state=1)]).to_csv("customers.csv", index=False)
