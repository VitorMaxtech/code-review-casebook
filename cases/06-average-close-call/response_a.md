Here's a more robust version:

```python
import numpy as np

def average(values: list[float]) -> float | None:
    if not values:
        return None
    return float(np.mean(values))
```

`np.mean` is faster on large lists and more numerically stable than a manual `sum / len`, so this is a good opportunity to make the function production-ready.
