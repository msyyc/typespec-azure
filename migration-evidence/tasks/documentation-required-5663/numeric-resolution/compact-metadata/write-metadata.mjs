import fs from "node:fs";

export function writeMetadata(file, value) {
  const stack = new Set();
  function* encode(input, arrayItem = false) {
    if (input && typeof input.toJSON === "function") input = input.toJSON();
    if (input === null || typeof input !== "object") {
      const encoded = JSON.stringify(input);
      yield encoded === undefined ? (arrayItem ? "null" : "") : encoded;
      return;
    }
    if (stack.has(input)) throw new TypeError("Circular metadata");
    stack.add(input);
    if (Array.isArray(input)) {
      yield "[";
      for (let index = 0; index < input.length; index++) {
        if (index) yield ",";
        yield* encode(input[index], true);
      }
      yield "]";
    } else {
      yield "{";
      let first = true;
      for (const key of Object.keys(input)) {
        const item = input[key];
        if (["undefined", "function", "symbol"].includes(typeof item)) continue;
        if (!first) yield ",";
        first = false;
        yield `${JSON.stringify(key)}:`;
        yield* encode(item);
      }
      yield "}";
    }
    stack.delete(input);
  }
  const handle = fs.openSync(file, "wx");
  let buffer = "";
  try {
    for (const chunk of encode(value)) {
      buffer += chunk;
      if (buffer.length >= 1024 * 1024) {
        fs.writeSync(handle, buffer);
        buffer = "";
      }
    }
    fs.writeSync(handle, `${buffer}\n`);
  } finally {
    fs.closeSync(handle);
  }
}
