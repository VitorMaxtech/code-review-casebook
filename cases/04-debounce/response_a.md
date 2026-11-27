Here's a lightweight debounce:

```javascript
function debounce(fn, waitMs) {
  let timer;
  const debounced = () => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(), waitMs);
  };
  debounced.cancel = () => clearTimeout(timer);
  return debounced;
}
```

Arrow functions keep `this` bound correctly, so you don't need to worry about `bind`. Each call resets the timer, and `cancel()` clears it.
