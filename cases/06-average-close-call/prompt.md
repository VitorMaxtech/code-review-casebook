# Prompt

> This function crashes with `ZeroDivisionError` when the list is empty. Fix it so it **returns `None` for an empty list**.
>
> ```python
> def average(values: list[float]) -> float | None:
>     return sum(values) / len(values)
> ```
>
> Constraints: **don't change the signature**, and **don't add dependencies**: this runs on a locked-down server that only has the Python standard library.
