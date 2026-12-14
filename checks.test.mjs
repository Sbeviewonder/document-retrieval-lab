import test from "node:test";
import assert from "node:assert/strict";
import {retrieve} from "./retrieval.mjs";
test("supports a retention question with the quoted evidence and page", () => {
  const evidence = retrieve("How many days are uploads retained?");
  assert.equal(evidence.page, 2);
  assert.match(evidence.body, /14 days/);
});
test("abstains on missing and cross-topic evidence", () => {
  assert.equal(retrieve("What is the Wi-Fi password?"), null);
  assert.equal(retrieve("retention cleanup approval external"), null);
});
