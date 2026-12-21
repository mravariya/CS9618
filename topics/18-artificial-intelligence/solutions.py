"""Original Topic 18 numeric models; no graph setup/search implementation.
Python 3.10+, standard library only. Pure functions do not mutate inputs.
The single-unit gradient model is not a multilayer trainer.
"""
from math import isfinite


def _numbers(values):
    result = tuple(values)
    if any(isinstance(v, bool) or not isinstance(v, (int, float))
           or not isfinite(v) for v in result):
        raise ValueError("finite real numbers required; booleans excluded")
    return result


def rank_frontier(rows, use_heuristic=True):
    """Lab 1: order supplied (label,g,h) rows only; NOT graph search.
    Unique nonempty string labels and finite non-negative costs required.
    Returns (label, priority) pairs; alphabetical priority ties.
    """
    clean, seen = [], set()
    for label, g, h in rows:
        if not isinstance(label, str) or not label or label in seen:
            raise ValueError("labels must be unique nonempty strings")
        g, h = _numbers((g, h))
        if g < 0 or h < 0:
            raise ValueError("costs must be non-negative")
        seen.add(label)
        clean.append((label, g + h if use_heuristic else g))
    return sorted(clean, key=lambda row: (row[1], row[0]))


def neuron(inputs, weights, bias=0):
    """Lab 2: weighted sum and a threshold activation at zero (inclusive)."""
    xs, ws = _numbers(inputs), _numbers(weights)
    bias, = _numbers((bias,))
    if not xs or len(xs) != len(ws):
        raise ValueError("equal, nonempty input and weight vectors required")
    z = sum(x * w for x, w in zip(xs, ws)) + bias
    return z, int(z >= 0)


def linear_predictions(xs, slope, intercept):
    """Lab 3: predict numeric targets, without fitting or extrapolation checks."""
    xs = _numbers(xs)
    slope, intercept = _numbers((slope, intercept))
    return [slope * x + intercept for x in xs]


def mean_squared_error(actual, predicted):
    """Lab 3: average squared residual; inputs must be equal and nonempty."""
    actual, predicted = _numbers(actual), _numbers(predicted)
    if not actual or len(actual) != len(predicted):
        raise ValueError("equal, nonempty target/prediction vectors required")
    return sum((y - p) ** 2 for y, p in zip(actual, predicted)) / len(actual)


def gradient_step(x, target, weight, bias, rate):
    """Lab 4: one linear unit, loss=(prediction-target)**2/2.
    Simultaneous parameter updates from OLD parameters; positive rate only.
    Returns new weight, new bias and OLD loss. No activation/hidden layer.
    """
    x, target, weight, bias, rate = _numbers((x, target, weight, bias, rate))
    if rate <= 0:
        raise ValueError("learning rate must be positive")
    error = weight * x + bias - target
    return weight - rate * error * x, bias - rate * error, error ** 2 / 2


def discounted_return(rewards, gamma=1):
    """Lab 5: fixed finite reward-sequence scoring, not an RL trainer.
    gamma lies in [0,1]; empty episode has return zero.
    """
    rewards = _numbers(rewards)
    gamma, = _numbers((gamma,))
    if not 0 <= gamma <= 1:
        raise ValueError("discount must lie between zero and one")
    total = 0
    for reward in reversed(rewards):
        total = reward + gamma * total
    return total
