const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const source = readFileSync(path.join(__dirname, '../js/home-credit-explorers.js'), 'utf8');
const { decisionSummary, scoreBars, referenceScoreBins } = vm.runInNewContext(source + '\n({decisionSummary, scoreBars, referenceScoreBins});');
const { v4 } = JSON.parse(readFileSync(path.join(__dirname, '../assets/projects/home-credit/results.json'), 'utf8'));

test('frozen holdout metrics use the positive class and the configured costs', () => {
  const result = decisionSummary(v4.decision.holdout, 1, 10);
  assert.equal(result.n, 61503);
  assert.equal(result.precision, 3403 / (3403 + 14102));
  assert.equal(result.recall, 3403 / (3403 + 1562));
  assert.equal(result.fpr, 14102 / (14102 + 42436));
  assert.equal(result.flagRate, 17505 / 61503);
  assert.equal(result.totalCost, 29722);
  assert.equal(result.cost, 29722 / 61503);
});

test('precision is undefined when no applications are flagged', () => {
  const result = decisionSummary([.99, 0, 0, 15, 5], 2, 9);
  assert.equal(result.precision, null);
  assert.equal(result.recall, 0);
  assert.equal(result.flagRate, 0);
  assert.equal(result.totalCost, 45);
});

test('score bins conserve class counts and reproduce threshold decisions', () => {
  const { development, holdout, scoreBins } = v4.decision;
  const sum = (values) => values.reduce((a, b) => a + b, 0);
  development.forEach(([, tp, fp, tn, fn], i) => {
    assert.equal(sum(scoreBins.development[0].slice(i + 1)), tp);
    assert.equal(sum(scoreBins.development[1].slice(i + 1)), fp);
    assert.equal(sum(scoreBins.development[0].slice(0, i + 1)), fn);
    assert.equal(sum(scoreBins.development[1].slice(0, i + 1)), tn);
  });
  const [threshold, tp, fp, tn, fn] = holdout;
  const index = scoreBins.edges.indexOf(threshold);
  assert.equal(sum(scoreBins.holdout[0].slice(index)), tp);
  assert.equal(sum(scoreBins.holdout[1].slice(index)), fp);
  assert.equal(sum(scoreBins.holdout[0].slice(0, index)), fn);
  assert.equal(sum(scoreBins.holdout[1].slice(0, index)), tn);
  const grouped = scoreBars(scoreBins.edges, scoreBins.development[0], 5);
  assert.equal(grouped.length, 20);
  assert.equal(sum(grouped.map(([, , count]) => count)), 19860);
});

test('stability cutoffs use only reference counts and conserve both populations', () => {
  const bins = v4.decision.scoreBins;
  const first = referenceScoreBins(bins);
  const altered = referenceScoreBins({ ...bins, holdout: bins.holdout.map((counts) => counts.slice().reverse()) });
  assert.deepEqual(first.cuts, altered.cuts);
  assert.ok(first.cuts.every((cut, i) => i === 0 || cut > first.cuts[i - 1]));
  assert.equal(first.counts.reduce((n, row) => n + row[0], 0), 246008);
  assert.equal(first.counts.reduce((n, row) => n + row[1], 0), 61503);
});
