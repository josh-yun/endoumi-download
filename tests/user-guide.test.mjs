import { createHash } from 'node:crypto';
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const site = fileURLToPath(new URL("../site/", import.meta.url));
const pages = [
  "download.html",
  ...readdirSync(resolve(site, "guide"))
    .filter((name) => name.endsWith(".html"))
    .map((name) => `guide/${name}`),
];

test("all guide pages have working local destinations, assets, and fragment IDs", () => {
  for (const file of pages) {
    const fullPath = resolve(site, file);
    const html = readFileSync(fullPath, "utf8");
    const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map((match) => match[1]);
    assert.equal(new Set(ids).size, ids.length, `duplicate ID in ${file}`);
    assert.equal(
      [...html.matchAll(/<h1\b/g)].length,
      1,
      `one main heading in ${file}`,
    );
    for (const match of html.matchAll(/\b(?:href|src)="([^"]+)"/g)) {
      const target = match[1];
      if (/^(?:https?:|mailto:|data:)/.test(target)) continue;
      const [pathAndQuery, fragment] = target.split("#");
      const path = pathAndQuery.split("?")[0];
      const local = path ? resolve(dirname(fullPath), path) : fullPath;
      const destination = path.endsWith("/")
        ? resolve(local, "index.html")
        : local;
      // Installers are supplied by the Pages release workflow.
      if (
        /downloads\/Endoumi-(?:Windows-x64\.exe|macOS\.dmg)$/.test(destination)
      )
        continue;
      assert(existsSync(destination), `broken destination ${file} → ${target}`);
      if (fragment && destination.endsWith(".html")) {
        assert(
          readFileSync(destination, "utf8").includes(`id="${fragment}"`),
          `missing fragment ${file} → ${target}`,
        );
      }
    }
  }
});

test("role overview pages expose every task as a real link without JavaScript", () => {
  for (const role of ["reception", "examiner", "reviewer"]) {
    const html = readFileSync(resolve(site, `guide/${role}.html`), "utf8");
    assert.match(html, /내가 할 일/);
    assert.match(html, /시작 전 확인/);
    assert.match(html, /인계 기준/);
    assert(
      [...html.matchAll(new RegExp(`href="${role}-[^\"]+\\.html"`, "g"))]
        .length >= 4,
    );
    assert(
      !html.includes('type="checkbox"'),
      "reading the manual must not simulate a completed clinical task",
    );
  }
});

test("current role guides include intake skip/edit, Windows pedal approval, and manual review", () => {
  assert.match(
    readFileSync(resolve(site, "guide/reception-intake.html"), "utf8"),
    /문진 건너뛰기/,
  );
  for (const role of ["reception", "reviewer"]) {
    assert.match(
      readFileSync(resolve(site, `guide/${role}-edit-intake.html`), "utf8"),
      /사전 문진 저장/,
    );
  }
  assert.match(
    readFileSync(resolve(site, "guide/examiner-prepare.html"), "utf8"),
    /Endoumi Foot Switch Connection/,
  );
  assert.match(
    readFileSync(resolve(site, "guide/reviewer-open.html"), "utf8"),
    /직접 입력·검토/,
  );
});

test('manual and download assets use current content versions to avoid stale cached styles', () => {
  for (const file of pages) {
    const html = readFileSync(resolve(site, file), 'utf8');
    const assets = [...html.matchAll(/(?:href|src)="((?:\.\.\/)?(?:styles\.css|guide\.css|app\.js|guide\.js))([^"]*)"/g)];
    assert.equal(assets.length, 4, `four shared assets in ${file}`);
    for (const [, assetPath, query] of assets) {
      const bytes = readFileSync(resolve(dirname(resolve(site, file)), assetPath));
      const version = createHash('sha256').update(bytes).digest('hex').slice(0, 12);
      assert.equal(query, `?v=${version}`, `stale asset URL in ${file}: ${assetPath}`);
    }
  }
});

test('every site header exposes exactly the same three main destinations', () => {
  for (const file of ['index.html', 'signup.html', 'connect/index.html', ...pages]) {
    const html = readFileSync(resolve(site, file), 'utf8');
    const header = html.match(/<header\b[^>]*>[\s\S]*?<\/header>/)?.[0];
    const nav = header?.match(/<nav\b[^>]*>([\s\S]*?)<\/nav>/)?.[1];
    assert(nav, `header navigation missing in ${file}`);
    const labels = [...nav.matchAll(/<a\b[^>]*>([^<]+)<\/a>/g)].map(match => match[1]);
    assert.deepEqual(labels, ['다운로드', '사용 안내', '병원 접속'], `main menu in ${file}`);
  }
});
