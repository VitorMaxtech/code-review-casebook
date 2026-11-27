```javascript
function debounce(fn, waitMs) {
  let timer = null;

  function debounced(...args) {
    clearTimeout(timer);
    timer = setTimeout(() => {
      timer = null;
      fn.apply(this, args);
    }, waitMs);
  }

  debounced.cancel = () => {
    clearTimeout(timer);
    timer = null;
  };

  return debounced;
}
```

`debounced` is a regular `function` on purpose: it receives the caller's `this`, and the arrow function inside `setTimeout` keeps it. `...args` is overwritten on every call, so `fn` always gets the arguments of the last one.

Usage:

```javascript
const save = debounce(function (text) { this.persist(text); }, 300);
input.addEventListener("input", (e) => save.call(editor, e.target.value));
```
