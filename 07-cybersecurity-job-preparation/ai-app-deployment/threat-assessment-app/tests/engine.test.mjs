// Runs the rules engine straight out of index.html, so the tests always cover the shipped code.
// Usage, from the threat-assessment-app folder: node --test tests/engine.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { existsSync, readFileSync } from 'node:fs';

const read = (name) => readFileSync(new URL(`../${name}`, import.meta.url), 'utf8').replace(/\r\n/g, '\n');
const html = read('index.html');
const script = /<script>([\s\S]*?)<\/script>/.exec(html)[1];
const MARKER = '/* ---------- Rendering:';
assert.ok(script.includes(MARKER), 'The marker between the engine and the page code is missing from index.html');
const analyze = new Function(`${script.slice(0, script.indexOf(MARKER))} return analyze; })(); `.replace('(() => {', 'return (() => {'))();

const line = (time, user, { ip = '192.0.2.10', place = 'Hanoi, VN', status = 'failed', extra = 'login' } = {}) =>
  `${time},${user},${ip},"${place}",${status},${extra}`;
const at = (minutes) => new Date(Date.UTC(2026, 11, 18, 8, minutes)).toISOString();
const report = (...lines) => {
  const result = analyze(lines.join('\n'));
  assert.equal(result.error, undefined);
  return result.report.sort((a, b) => a.lineNo - b.lineNo);
};
const rules = (...lines) => report(...lines).map((e) => e.rule);

test('CSP hash matches the inline script', () => {
  const hash = createHash('sha256').update(script).digest('base64');
  assert.ok(html.includes(`script-src 'sha256-${hash}'`), `Browsers will block the script. Set the CSP hash to sha256-${hash}`);
});

test('The whole page script parses, not only the engine', () => {
  assert.doesNotThrow(() => new Function(script));
});

test('H1: three failures inside 10 minutes, boundary included', () => {
  assert.deepEqual(rules(line(at(0), 'amy'), line(at(5), 'amy'), line(at(10), 'amy')), ['H1', 'H1', 'H1']);
});

test('H1: failures spread out over time stay M1', () => {
  assert.deepEqual(rules(line(at(0), 'amy'), line(at(5), 'amy'), line(at(11), 'amy')), ['M1', 'M1', 'M1']);
  assert.deepEqual(rules(...['09-01', '10-15', '12-01'].map((d) => line(`2026-${d}T08:00:00Z`, 'amy'))), ['M1', 'M1', 'M1']);
});

test('H1: an isolated failure is not pulled into a burst, and input order does not matter', () => {
  assert.deepEqual(rules(line(at(300), 'amy'), line(at(4), 'amy'), line(at(0), 'AMY'), line(at(2), 'amy')), ['M1', 'H1', 'H1', 'H1']);
});

test('H4: five users from one IP inside 10 minutes', () => {
  const spray = [0, 1, 2, 3, 4].map((i) => line(at(i), `user${i}`));
  assert.deepEqual(rules(...spray), Array(5).fill('H4'));
  assert.deepEqual(rules(...spray.slice(0, 4)), Array(4).fill('M1'));
});

test('H4: not raised for different IPs, slow failures or one repeated user', () => {
  assert.deepEqual(rules(...[0, 1, 2, 3, 4].map((i) => line(at(i), `user${i}`, { ip: `192.0.2.${i + 1}` }))), Array(5).fill('M1'));
  assert.deepEqual(rules(...[0, 1, 2, 3, 4].map((i) => line(at(i * 5), `user${i}`))), Array(5).fill('M1'));
  assert.deepEqual(rules(...[0, 1, 2, 3, 4].map((i) => line(at(i), 'amy'))), Array(5).fill('H1'));
});

test('R2: a success after a burst or from a spraying IP needs review, for 24 hours', () => {
  const burst = [0, 1, 2].map((i) => line(at(i), 'amy'));
  const spray = [0, 1, 2, 3, 4].map((i) => line(at(i), `user${i}`));
  const ok = (minutes, user) => line(at(minutes), user, { status: 'success' });
  assert.equal(rules(...burst, ok(5, 'amy')).at(-1), 'R2');
  assert.equal(rules(...burst, ok(60 * 25, 'amy')).at(-1), 'L2');
  assert.equal(rules(...spray, ok(6, 'zoe')).at(-1), 'R2');
  assert.equal(rules(ok(-5, 'zoe'), ...spray)[0], 'L2');
});

test('H3: a maintenance tag in the log never lowers a privilege change', () => {
  const change = (extra) => report(line(at(0), 'eve', { status: 'success', extra: `role_change,role=admin${extra}` }))[0];
  for (const tag of ['', ',maintenance_window=true', ',[MAINT]']) {
    assert.equal(change(tag).rule, 'H3', `tag "${tag}"`);
  }
  assert.match(change(',maintenance_window=true').next, /change ticket/);
});

test('L1: privilege change inside the Sunday 02:00-04:00 UTC window', () => {
  const change = (time) => rules(line(time, 'ops', { status: 'success', extra: 'role_change' }))[0];
  assert.equal(change('2026-12-20T02:00:00Z'), 'L1');
  assert.equal(change('2026-12-20T03:59:59Z'), 'L1');
  assert.equal(change('2026-12-20T04:00:00Z'), 'H3');
  assert.equal(change('2026-12-20T09:30:00+07:00'), 'L1');
});

test('H2 and M2: impossible travel versus a new location', () => {
  const login = (minutes, place) => line(at(minutes), 'mia', { place, status: 'success' });
  assert.deepEqual(rules(login(0, 'Madrid, ES'), login(35, 'Singapore, SG')), ['H2', 'H2']);
  assert.deepEqual(rules(login(0, 'Madrid, ES'), login(60 * 24, 'Singapore, SG')), ['L2', 'M2']);
});

test('R1: incomplete events are never evidence against other events', () => {
  assert.deepEqual(rules(line(at(0), 'amy'), line(at(1), 'amy'), line(at(2), 'amy', { ip: '' })), ['M1', 'M1', 'R1']);
});

test('Empty and unrecognizable input returns an error', () => {
  assert.ok(analyze('   ').error);
  assert.ok(analyze('hello world').error);
});

test('The largest allowed batch is analyzed quickly', () => {
  const lines = Array.from({ length: 5000 }, (_, i) => line(at(0), `user${i}`));
  const start = performance.now();
  assert.ok(rules(...lines).every((rule) => rule === 'H4'));
  assert.ok(performance.now() - start < 5000);
});

test('The built-in sample is identical to sample-logs.txt', () => {
  const sample = new Function(`return ${/const SAMPLE = (`[^`]*`);/.exec(script)[1]};`)();
  assert.equal(sample, read('sample-logs.txt').trim());
});

test('The page loads only its own photos', () => {
  assert.match(html, /default-src 'none'; [^"]*img-src 'self';/);
  assert.doesNotMatch(html, /connect-src/);
  for (const [, file] of html.matchAll(/url\((assets\/[^)]+)\)/g)) assert.ok(existsSync(new URL(`../${file}`, import.meta.url)), `${file} is missing`);
  assert.doesNotMatch(html, /(?:src|href)="https?:|url\(["']?https?:|@import/);
});

test('Sample logs keep their expected ratings', () => {
  const counts = {};
  report(read('sample-logs.txt')).forEach((e) => { counts[e.severity] = (counts[e.severity] || 0) + 1; });
  assert.deepEqual(counts, { High: 12, Medium: 3, Low: 7, 'Needs Review': 4 });
});
