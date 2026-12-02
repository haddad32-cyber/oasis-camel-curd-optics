// Run against a disposable PATCHED origin checkout and the checked-out Drumline Worker.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { join } from "node:path";

const [origin, drumline] = process.argv.slice(2);
if (!origin || !drumline) throw Error("Usage: node check-overlay.mjs PATCHED_CATALOG_ROOT DRUMLINE_ROOT");
const workerText = await readFile(join(drumline, "website/worker/src/index.js"), "utf8");
const { default: worker } = await import("data:text/javascript;base64," + Buffer.from(workerText).toString("base64"));

async function overlay(path, body) {
  const url = "https://example.test" + path;
  globalThis.fetch = async request => {
    assert.equal(request.url, url);
    return new Response(body);
  };
  return (await worker.fetch(new Request(url))).text();
}

const registry = await readFile(join(origin, "public/data/products.json"), "utf8");
const once = await overlay("/data/products.json", registry);
const twice = await overlay("/data/products.json", once);
const products = JSON.parse(once).products;
assert.deepEqual(JSON.parse(twice).products, products);
const id = "camel-curd-optics";
const route = p => new URL(p.url, "https://example.test").pathname.replace(/\/+$/, "");
assert.equal(new Set(products.map(p => p.id)).size, products.length, "duplicate id");
assert.equal(new Set(products.map(route)).size, products.length, "duplicate route");
for (const expected of [id, "ptadsp", "fish", "chicken", "pivoteye", "hatch", "drumline", "wool-ridge", "kid-call"]) {
  assert.ok(products.some(p => p.id === expected), expected + " missing");
}
assert.equal(route(products.find(p => p.id === id)), "/products/" + id);
const home = await readFile(join(origin, "public/assets/js/home.js"), "utf8");
const js = await overlay("/assets/js/home.js", home);
assert.equal(await overlay("/assets/js/home.js", js), js);
for (const visual of ["curdCup", "kidCall", "woolRidge", "vibration"]) {
  assert.equal(js.split(visual + "(canvas) {").length - 1, 1, "expected one " + visual);
}
console.log(products.length + " unique products and routes. Four project visuals survive two Worker passes.");
