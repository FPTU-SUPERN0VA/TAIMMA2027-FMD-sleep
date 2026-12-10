"""Shared preprocessing for Steps 5-9 (TAIMMA 2027 FMD paper)."""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

SEED = 42
CONT = ["bmi", "vegetable_per_day", "fruit_per_day", "drinks_per_week",
        "fries_per_day", "phys_unhealthy_days", "sleep_hours", "n_children"]
ORD = ["income", "checkup_recency", "general_health", "education", "age_group", "diabetes"]


def feature_groups(feats):
    """Return (continuous, ordinal, binary) column lists, restricted to `feats`."""
    return ([c for c in CONT if c in feats], [c for c in ORD if c in feats],
            [c for c in feats if c not in CONT + ORD])


def make_prep(feats, scale=True):
    """Impute (+ missing-indicator columns) and optionally standardise.

    scale=True  -> for logistic regression
    scale=False -> for random forest (trees do not need scaling)
    LightGBM / XGBoost handle NaN natively and need no preprocessing.
    Fitted inside each CV fold / on train only, so nothing leaks from test.
    """
    cont, ord_, binary = feature_groups(feats)
    num = [("imp", SimpleImputer(strategy="median", add_indicator=True))]
    if scale:
        num.append(("sc", StandardScaler()))
    return ColumnTransformer(
        [("cont", Pipeline(num), cont),
         ("ord", Pipeline(num), ord_),
         ("bin", SimpleImputer(strategy="most_frequent", add_indicator=True), binary)],
        verbose_feature_names_out=False)


def make_cv(seed=SEED):
    return StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
