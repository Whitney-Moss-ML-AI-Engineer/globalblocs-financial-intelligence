from scipy import stats
from distribution_catalog import DISTRIBUTIONS

ALLOWED = {item["id"]: item for item in DISTRIBUTIONS}

def distribution_catalog():
    return {"library": "scipy.stats", "count": len(DISTRIBUTIONS), "items": DISTRIBUTIONS}

def evaluate_distribution(distribution, shape_args=None, loc=0.0, scale=1.0, x_values=None, probabilities=None):
    if distribution not in ALLOWED:
        raise ValueError("Distribution is not in the supported catalog.")
    shape_args = [] if shape_args is None else shape_args
    x_values = [] if x_values is None else x_values
    probabilities = [] if probabilities is None else probabilities
    if not isinstance(shape_args, list) or len(shape_args) > 4 or any(not isinstance(v,(int,float)) for v in shape_args):
        raise ValueError("shape_args must contain at most four numeric values.")
    if not isinstance(loc,(int,float)) or not isinstance(scale,(int,float)) or scale <= 0:
        raise ValueError("loc must be numeric and scale must be greater than zero.")
    if len(x_values)>250 or len(probabilities)>250:
        raise ValueError("At most 250 evaluation points are permitted.")
    if any(not isinstance(v,(int,float)) for v in x_values+probabilities):
        raise ValueError("Evaluation points must be numeric.")
    if any(v<0 or v>1 for v in probabilities):
        raise ValueError("PPF probabilities must be between zero and one.")
    meta = ALLOWED[distribution]
    if meta["kind"] == "discrete":
        if scale != 1:
            raise ValueError("SciPy discrete distributions support loc but not scale; use scale=1.")
        frozen = getattr(stats, meta["scipy"])(*shape_args, loc=loc)
    else:
        frozen = getattr(stats, meta["scipy"])(*shape_args, loc=loc, scale=scale)
    density_name = "pmf" if meta["kind"] == "discrete" else "pdf"
    density = getattr(frozen, density_name)
    return {
      "distribution": distribution, "name": meta["name"], "kind": meta["kind"],
      "functions": meta["functions"],
      "evaluations": [{"x":float(x),density_name:float(density(x)),"cdf":float(frozen.cdf(x))} for x in x_values],
      "quantiles": [{"probability":float(p),"ppf":float(frozen.ppf(p))} for p in probabilities],
      "mean":float(frozen.mean()), "variance":float(frozen.var()),
      "parameters":{"shape_args":shape_args,"loc":loc,"scale":scale},
      "notes":"Cauchy mean and variance are undefined and returned as NaN. Confirm parameter validity and fit diagnostics."
    }
