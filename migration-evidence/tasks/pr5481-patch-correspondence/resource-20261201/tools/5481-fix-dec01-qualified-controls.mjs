import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const original = path.join(path.dirname(fileURLToPath(import.meta.url)), "5481-fix-dec01-controls.mjs");
let source = fs.readFileSync(original, "utf8");
const needle = "const receipts = [];";
assert.equal(source.split(needle).length, 2);
source = source.replace(needle, `
const id = 'Azure.Core.armResourceIdentifier<[{ type: "Contoso.Widgets/widgets" }]>';
cases.push(
  { name: "independent-nominal-resource-identifiers",
    source: resource("value?: " + id + ";", "value?: " + id + ";"), messages: [] },
  { name: "independent-nominal-resource-identifier-arrays",
    source: resource("value?: " + id + "[];", "value?: " + id + "[];"), messages: [] },
  { name: "partial-array-item-contract",
    source: resource("value?: { name?: string }[];", "value?: { name: string; count: int32 }[];"),
    messages: [] },
  { name: "nullable-map-reset",
    source: resource("value?: Record<string | null>;", "value?: Record<string>;"), messages: [] },
  { name: "incompatible-primitive-array-item",
    source: resource("value?: int32[];", "value?: string[];"), messages: [incompatible] },
  { name: "incompatible-null-array-item",
    source: resource("value?: (string | null)[];", "value?: string[];"), messages: [incompatible] },
  { name: "incompatible-unknown-map-value",
    source: resource("value?: Record<unknown>;", "value?: Record<{ name?: string }>;"),
    messages: [incompatible] },
);
${needle}`);
await import(`data:text/javascript;base64,${Buffer.from(source).toString("base64")}`);
