import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";

export const expectedFixtureSha256 = "45fe32de940a44c399c6aaa4d93b9c985049fbb5ec540a733e1ad46436752dbe";

export async function loadSecretFixture(file = new URL("./fixtures/secret-branch-fixture.json", import.meta.url)) {
  const bytes = await readFile(file);
  assert.equal(createHash("sha256").update(bytes).digest("hex"), expectedFixtureSha256,
    "Secret branch fixture SHA256 mismatch");
  return JSON.parse(bytes);
}
