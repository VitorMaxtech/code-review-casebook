// Loads the response's code and checks it with Node's fake timers.
import { readFileSync } from "node:fs";
import { mock } from "node:test";

const code = readFileSync(process.argv[2], "utf8");
const results = [];

function check(name, body) {
  mock.timers.enable({ apis: ["setTimeout"] });
  try {
    const debounce = new Function(`${code}\nreturn debounce;`)();
    body(debounce);
    results.push({ name, ok: true, detail: "" });
  } catch (e) {
    results.push({ name, ok: false, detail: e.message });
  } finally {
    mock.timers.reset();
  }
}

const eq = (actual, expected, context) => {
  const a = JSON.stringify(actual), b = JSON.stringify(expected);
  if (a !== b) throw new Error(`${context}: expected ${b}, got ${a}`);
};

check("calls once after the wait", (debounce) => {
  let calls = 0;
  const d = debounce(() => calls++, 100);
  d(); d(); d();
  mock.timers.tick(99);
  eq(calls, 0, "calls at 99ms");
  mock.timers.tick(1);
  eq(calls, 1, "calls at 100ms");
});

check("each call restarts the wait", (debounce) => {
  let calls = 0;
  const d = debounce(() => calls++, 100);
  d(); mock.timers.tick(60);
  d(); mock.timers.tick(60);
  eq(calls, 0, "calls 120ms after the first call, 60ms after the last");
  mock.timers.tick(40);
  eq(calls, 1, "calls 100ms after the last call");
});

check("passes the arguments of the last call", (debounce) => {
  const seen = [];
  const d = debounce((...args) => seen.push(args), 50);
  d("a"); d("b", 2);
  mock.timers.tick(50);
  eq(seen, [["b", 2]], "arguments received by fn");
});

check("keeps the caller's this", (debounce) => {
  let receivedThis;
  const d = debounce(function () { receivedThis = this; }, 50);
  const editor = { name: "editor" };
  d.call(editor);
  mock.timers.tick(50);
  eq(receivedThis === editor, true, "fn's this is the object d was called on");
});

check("works as a method", (debounce) => {
  const counter = { count: 0, bump: null };
  counter.bump = debounce(function (by) { this.count += by; }, 50);
  counter.bump(5);
  mock.timers.tick(50);
  eq(counter.count, 5, "counter.count after counter.bump(5)");
});

check("cancel drops the pending call", (debounce) => {
  let calls = 0;
  const d = debounce(() => calls++, 50);
  d(); d.cancel();
  mock.timers.tick(100);
  eq(calls, 0, "calls after cancel");
});

check("usable again after cancel", (debounce) => {
  let calls = 0;
  const d = debounce(() => calls++, 50);
  d(); d.cancel(); d();
  mock.timers.tick(50);
  eq(calls, 1, "calls after cancel and a new call");
});

console.log(JSON.stringify(results));
