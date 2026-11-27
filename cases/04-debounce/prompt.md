# Prompt

> Write `debounce(fn, waitMs)` in JavaScript, no libraries.
>
> The returned function should wait until `waitMs` milliseconds have passed since the **last** call, and then call `fn` **once**, with the **arguments of that last call** and the **same `this`** it was called with. Also give it a `.cancel()` method that drops a pending call.
