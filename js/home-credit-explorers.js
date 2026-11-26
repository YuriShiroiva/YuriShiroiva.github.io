/* Interactive figures. Rendering primitives and locale formatters live in home-credit.js. */
function choice(label, options) {
  const wrapper = node('label', label, { class: 'credit-choice' });
  const select = node('select');
  options.forEach(([value, name]) => select.append(node('option', name, { value })));
  wrapper.append(select);
  return { wrapper, select };
}

function disclosure(label, ...children) {
  const element = node('details', null, { class: 'credit-disclosure' });
  element.append(node('summary', label), ...children);
  return element;
}

function pointerFraction(svg, event) {
  const point = new DOMPoint(event.clientX, event.clientY).matrixTransform(svg.getScreenCTM().inverse());
  return Math.max(0, Math.min(1, (point.x - plotArea.left) / (plotArea.right - plotArea.left)));
}

function attachPointReader(figure, svg, points, x, y, describe, color, xMax) {
  const reader = node('output', null, { class: 'credit-reader', 'aria-live': 'off' });
  const hint = translate('Passe o ponteiro ou use as setas para explorar.', 'Hover or use the arrow keys to inspect.');
  const mark = svgNode('circle', { r: 4, fill: color, stroke: '#fff', 'stroke-width': 1.3, visibility: 'hidden' });
  let index = 0;
  const reveal = (i, announce) => {
    index = i;
    const point = points[i];
    mark.setAttribute('cx', x(point[0]));
    mark.setAttribute('cy', y(point[1]));
    mark.setAttribute('visibility', 'visible');
    reader.setAttribute('aria-live', announce ? 'polite' : 'off');
    reader.textContent = describe(point);
  };
  const clear = () => {
    mark.setAttribute('visibility', 'hidden');
    reader.textContent = hint;
  };
  svg.append(mark);
  svg.setAttribute('tabindex', '0');
  svg.setAttribute('aria-label', svg.getAttribute('aria-label') + ' ' + hint);
  svg.addEventListener('pointermove', (event) => {
    const fraction = pointerFraction(svg, event) * xMax;
    const nearest = points.reduce((best, point, i) =>
      Math.abs(point[0] - fraction) < Math.abs(points[best][0] - fraction) ? i : best, 0);
    reveal(nearest, false);
  });
  svg.addEventListener('pointerleave', clear);
  svg.addEventListener('blur', clear);
  svg.addEventListener('keydown', (event) => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    const offset = event.key === 'ArrowRight' ? 1 : -1;
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? points.length - 1 : index + offset;
    reveal(Math.max(0, Math.min(points.length - 1, next)), true);
  });
  clear();
  figure.append(reader);
}

function classBar() {
  const chart = node('div');
  const bar = node('div', null, { class: 'credit-target-bar', 'aria-hidden': 'true' });
  const fill = node('span');
  bar.append(fill);
  const labels = node('div', null, { class: 'credit-target-labels', 'aria-live': 'polite' });
  chart.append(bar, labels);
  return {
    chart,
    set(rate, format, negativeLabel, positiveLabel) {
      fill.style.width = `${rate * 100}%`;
      labels.replaceChildren(...[[negativeLabel, format(1 - rate, 0)], [positiveLabel, format(rate, 1)]].map(([name, value]) => {
        const item = node('div', name);
        item.append(node('strong', value));
        return item;
      }));
    },
  };
}

function setupImbalance() {
  const figure = document.querySelector('[data-imbalance]');
  const host = figure.querySelector('[data-imbalance-chart]');
  const format = choice(translate('Exibir', 'Show'), [
    ['count', translate('Contagens', 'Counts')], ['proportion', translate('Proporções', 'Proportions')],
  ]);
  const real = classBar();
  const counts = [282686, 24825];
  const prevalence = counts[1] / (counts[0] + counts[1]);
  const updateReal = () => real.set(prevalence, (rate, i) =>
    format.select.value === 'count' ? number.format(counts[i]) : percent(rate),
  translate('TARGET 0 · Sem dificuldade', 'TARGET 0 · No difficulty'),
  translate('TARGET 1 · Com dificuldade', 'TARGET 1 · Repayment difficulty'));
  format.select.addEventListener('change', updateReal);
  updateReal();
  const hypothetical = classBar();
  const status = node('p', null, { class: 'credit-measure', role: 'status' });
  const input = decisionControl('credit-hypothetical-prevalence', translate('Prevalência hipotética', 'Hypothetical prevalence'), 0, 100, 8);
  const controls = node('div', null, { class: 'credit-controls' });
  controls.append(input.label);
  const update = () => {
    const rate = Number(input.input.value) / 100;
    input.output.value = percent(rate);
    hypothetical.set(rate, percent, 'TARGET 0', 'TARGET 1');
    status.textContent = translate(
      `Sempre prever TARGET 0: acurácia de ${percent(1 - rate)} · recall positivo ${rate === 0 ? 'indefinido' : '0%'}.`,
      `Always predicting TARGET 0: ${percent(1 - rate)} accuracy · positive recall ${rate === 0 ? 'undefined' : '0%'}.`,
    );
  };
  input.input.addEventListener('input', update);
  update();
  host.append(format.wrapper, real.chart, disclosure(
    translate('Simulação didática · mudar a prevalência', 'Teaching simulation · change prevalence'),
    controls, hypothetical.chart, status,
  ));
  figure.querySelector('.credit-legend').hidden = true;
}

function scoreBars(edges, values, chunkSize) {
  const bars = [];
  for (let start = 0; start < values.length; start += chunkSize) {
    const end = Math.min(start + chunkSize, values.length);
    bars.push([edges[start], edges[end], values.slice(start, end).reduce((a, b) => a + b, 0)]);
  }
  return bars;
}

function combineCounts([positives, negatives]) {
  return positives.map((value, index) => value + negatives[index]);
}

function decisionSummary(row, falseCost, missedCost) {
  const [threshold, tp, fp, tn, fn] = row;
  const n = tp + fp + tn + fn;
  const totalCost = falseCost * fp + missedCost * fn;
  return {
    threshold, tp, fp, tn, fn, n,
    precision: tp + fp ? tp / (tp + fp) : null,
    recall: tp / (tp + fn),
    fpr: fp / (fp + tn),
    flagRate: (tp + fp) / n,
    cost: totalCost / n, totalCost,
  };
}

function thresholdHistogram(bins, threshold) {
  const [positives] = bins.development;
  const total = scoreBars(bins.edges, combineCounts(bins.development), 2);
  const difficult = scoreBars(bins.edges, positives, 2);
  const chart = plot(
    translate('Figura 5. Onde o limiar corta a distribuição de scores?', 'Figure 5. Where does the threshold cut the score distribution?'),
    translate('Probabilidade calibrada', 'Calibrated probability'), translate('Solicitações por faixa', 'Applications per bin'),
    [
      { name: translate('Sem dificuldade', 'No repayment difficulty'), bars: total, color: '#28678a' },
      { name: translate('Com dificuldade', 'Repayment difficulty'), bars: difficult, color: '#a55a34' },
    ],
    { yMax: Math.max(4000, Math.ceil(Math.max(...total.map(([, , value]) => value)) / 4000) * 4000),
      note: translate('Fonte: v4_threshold_development.csv. Faixas de 2 p.p., derivadas pela diferença entre contagens cumulativas. Arraste o marcador ou use o controle de limiar.', 'Source: v4_threshold_development.csv. Two-percentage-point bins derived by differencing cumulative counts. Drag the marker or use the threshold control.') },
  );
  const svg = chart.querySelector('svg');
  svg.setAttribute('data-drag', '');
  const { left, right, top, bottom } = plotArea;
  const guide = svgNode('line', { y1: top, y2: bottom, class: 'credit-guide' });
  svg.append(guide);
  const sync = () => {
    const x = left + (right - left) * Number(threshold.value) / 100;
    guide.setAttribute('x1', x);
    guide.setAttribute('x2', x);
  };
  const move = (event) => {
    const value = Math.min(99, Math.max(1, Math.round(pointerFraction(svg, event) * 100)));
    if (value === Number(threshold.value)) return;
    threshold.value = value;
    threshold.dispatchEvent(new Event('input', { bubbles: true }));
  };
  svg.addEventListener('pointerdown', (event) => {
    if (event.button !== 0) return;
    svg.setPointerCapture(event.pointerId);
    move(event);
  });
  svg.addEventListener('pointermove', (event) => {
    if (svg.hasPointerCapture(event.pointerId)) move(event);
  });
  return { chart, sync };
}

// Select cutoffs using reference counts only, at the resolution of the V4 export.
function referenceScoreBins(bins) {
  const reference = combineCounts(bins.development);
  const evaluation = combineCounts(bins.holdout);
  const sum = (values) => values.reduce((a, b) => a + b, 0);
  const total = sum(reference);
  const ends = [];
  let accumulated = 0;
  let decile = 1;
  reference.forEach((count, index) => {
    accumulated += count;
    if (decile < 10 && accumulated >= total * decile / 10) {
      if (index + 1 < reference.length) ends.push(index + 1);
      while (decile < 10 && accumulated >= total * decile / 10) decile += 1;
    }
  });
  const cuts = ends.map((end) => bins.edges[end]);
  let start = 0;
  const counts = [...ends, reference.length].map((end) => {
    const pair = [sum(reference.slice(start, end)), sum(evaluation.slice(start, end))];
    start = end;
    return pair;
  });
  return { cuts, counts };
}

function attachBinReader(chart, labels, shares, counts, reference) {
  const svg = chart.querySelector('svg');
  const hint = translate('Passe o ponteiro ou use as setas para comparar uma faixa.', 'Hover or use the arrow keys to compare a bin.');
  const { left, right, top, bottom } = plotArea;
  const width = (right - left) / labels.length;
  const focus = svgNode('rect', { y: top, width, height: bottom - top, fill: '#28678a', opacity: '.12', visibility: 'hidden', 'pointer-events': 'none' });
  const reader = node('output', hint, { class: 'credit-reader credit-bin-reader', 'aria-live': 'off' });
  let index = -1;
  function select(next, announce) {
    index = Math.max(0, Math.min(labels.length - 1, next));
    focus.setAttribute('x', left + width * index);
    focus.setAttribute('visibility', 'visible');
    reader.setAttribute('aria-live', announce ? 'polite' : 'off');
    reader.textContent = `${labels[index]} · ${reference}: ${percent(shares[index][0])} (n = ${number.format(counts[index][0])}) · Holdout: ${percent(shares[index][1])} (n = ${number.format(counts[index][1])})`;
  }
  function clear() {
    focus.setAttribute('visibility', 'hidden');
    reader.setAttribute('aria-live', 'off');
    reader.textContent = hint;
  }
  svg.append(focus);
  svg.setAttribute('tabindex', '0');
  svg.setAttribute('aria-label', svg.getAttribute('aria-label') + ' ' + hint);
  svg.addEventListener('pointermove', (event) => select(Math.floor(pointerFraction(svg, event) * labels.length), false));
  svg.addEventListener('pointerleave', clear);
  svg.addEventListener('blur', clear);
  svg.addEventListener('keydown', (event) => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    select(event.key === 'Home' ? 0 : event.key === 'End' ? labels.length - 1 : index + (event.key === 'ArrowRight' ? 1 : -1), true);
  });
  chart.append(reader);
}

async function renderIndependentV41(run) {
  const names = {
    raw: translate('Original', 'Original'),
    sigmoid: translate('Sigmoide', 'Sigmoid'),
    isotonic: translate('Isotônica', 'Isotonic'),
  };
  const variants = run.variants;
  const metrics = ['rocAuc', 'averagePrecision', 'brier', 'logLoss'];
  if (!Array.isArray(variants) || variants.length !== 3
      || Object.keys(names).some((key) => !variants.some((variant) => variant.key === key))
      || !variants.every((variant) => validCurve(variant.curve)
        && metrics.slice(0, 3).every((key) => unitValue(variant[key]))
        && Number.isFinite(variant.logLoss) && variant.logLoss >= 0)
      || !Number.isSafeInteger(run.shapSampleSize) || run.shapSampleSize <= 0
      || !Array.isArray(run.shap) || run.shap.length === 0) throw new Error('Invalid V4.1 manifest');
  if (!run.shap.every(({ feature, meanAbs, bins }) => typeof feature === 'string'
      && Number.isFinite(meanAbs) && meanAbs >= 0 && Array.isArray(bins) && bins.length > 0
      && bins.every(([a, b, n]) => Number.isFinite(a) && Number.isFinite(b) && b > a && Number.isSafeInteger(n) && n >= 10)
      && bins.reduce((sum, [, , n]) => sum + n, 0) === run.shapSampleSize)) {
    throw new Error('Invalid V4.1 SHAP histogram');
  }

  const line = await loadCreditLine();
  const calibration = document.querySelector('[data-result="calibration-v41"]');
  const method = choice(translate('Método', 'Method'), variants.map(({ key }) => [key, names[key]]));
  const numbers = node('p', null, { class: 'credit-measure', 'aria-live': 'polite' });
  const reliability = node('div', null, { class: 'credit-calibration-figure' });
  const format = new Intl.NumberFormat(document.documentElement.lang, { minimumFractionDigits: 6, maximumFractionDigits: 6 }).format;
  const limit = Math.max(.2, Math.ceil(Math.max(...variants.flatMap(({ curve }) => curve.flat())) * 5) / 5);
  const metricNames = ['ROC-AUC', 'Average Precision', 'Brier Score', 'Log Loss'];
  function selectMethod() {
    const variant = variants.find(({ key }) => key === method.select.value);
    numbers.textContent = metrics.map((key, i) => `${metricNames[i]} ${format(variant[key])}`).join(' · ');
    reliability.replaceChildren(plot(
      translate('V4.1 · A frequência observada acompanha as probabilidades?', 'V4.1 · Does observed frequency track the probabilities?'),
      translate('Probabilidade média prevista', 'Mean predicted probability'), translate('Fração positiva observada', 'Observed positive fraction'),
      [
        { name: names[variant.key], points: variant.curve },
        { name: translate('Calibração ideal', 'Ideal calibration'), points: [[0, 0], [limit, limit]], reference: true },
      ],
      { line, xMax: limit, yMax: limit, yPercent: true, inspect: true,
        note: translate('Fonte: v4_1_calibration_curves.csv. Dez faixas por quantis de cada método no mesmo holdout, na mesma escala.', 'Source: v4_1_calibration_curves.csv. Ten quantile bins per method on the same holdout and a shared scale.') },
    ));
  }
  method.select.addEventListener('change', selectMethod);
  const best = (key) => variants.reduce((lowest, variant) => variant[key] < lowest[key] ? variant : lowest);
  const brierBest = best('brier');
  const lossBest = best('logLoss');
  const conclusion = brierBest.key === 'raw' && lossBest.key === 'raw'
    ? translate('No holdout da V4.1, nenhum calibrador reduziu o Brier Score ou o Log Loss em relação às probabilidades originais.',
      'On the V4.1 holdout, neither calibrator reduced Brier score or log loss relative to the original probabilities.')
    : translate(`Menor Brier Score: ${names[brierBest.key]}. Menor Log Loss: ${names[lossBest.key]}.`,
      `Lowest Brier score: ${names[brierBest.key]}. Lowest log loss: ${names[lossBest.key]}.`);
  calibration.append(method.wrapper, numbers, reliability, node('p', conclusion, { 'data-v41-conclusion': '' }), disclosure(
    translate('Ver métricas dos três métodos', 'View metrics for all three methods'),
    table(translate('Métricas no holdout da V4.1', 'V4.1 holdout metrics'),
      [translate('Método', 'Method'), ...metricNames], variants.map((v) => [names[v.key], ...metrics.map((key) => format(v[key]))])),
  ));
  selectMethod();

  const host = document.querySelector('[data-result="shap-v41"]');
  const feature = choice(translate('Variável', 'Feature'), run.shap.map((item) => [item.feature, item.feature]));
  const stat = node('p', null, { class: 'credit-measure', 'aria-live': 'polite' });
  const distribution = node('div');
  const details = node('div');
  function selectFeature() {
    const item = run.shap.find((entry) => entry.feature === feature.select.value);
    const min = item.bins[0][0];
    const max = item.bins.at(-1)[1];
    const position = (value) => (value - min) / (max - min);
    const density = item.bins.map(([a, b, n]) => n / (run.shapSampleSize * (b - a)));
    const bars = item.bins.flatMap(([a, b], i) => [[position(a), density[i]], [position(b), density[i]]]);
    const xTicks = [0, .25, .5, .75, 1].map((p) => [p, number.format(Number((min + p * (max - min)).toFixed(3)))]);
    const chart = plot(
      translate('V4.1 · Histograma de densidade SHAP', 'V4.1 · SHAP density histogram'),
      translate('Contribuição SHAP', 'SHAP contribution'),
      translate('Densidade', 'Density'), [{ name: item.feature, points: bars }],
      { line, xTicks, yMax: Math.max(...density), note: translate('Fonte: agregados de v4_1_shap_individual.csv. Cada faixa reúne pelo menos dez contribuições. A área representa proporção e o eixo horizontal varia por atributo.', 'Source: aggregates of v4_1_shap_individual.csv. Each bin groups at least ten contributions. Area represents share and the horizontal axis varies by feature.') },
    );
    if (min < 0 && max > 0) {
      const x = plotArea.left + position(0) * (plotArea.right - plotArea.left);
      chart.querySelector('svg').append(svgNode('line', { x1: x, x2: x, y1: plotArea.top, y2: plotArea.bottom, stroke: '#8c562d', 'stroke-dasharray': '3 3' }));
    }
    const missing = item.missing == null ? '< 10' : number.format(item.missing);
    stat.textContent = `mean |SHAP| ${metric(item.meanAbs)} · ${translate('Valores ausentes', 'Missing feature values')}: ${missing} / ${number.format(run.shapSampleSize)}`;
    distribution.replaceChildren(chart);
    details.replaceChildren(table(translate('Contribuições agregadas por faixa', 'Aggregated contributions by bin'),
      [translate('Faixa SHAP', 'SHAP bin'), 'n', translate('Proporção', 'Share')],
      item.bins.map(([a, b, n]) => [`[${number.format(a)}; ${number.format(b)})`, number.format(n), percent(n / run.shapSampleSize)])));
  }
  feature.select.addEventListener('change', selectFeature);
  host.append(feature.wrapper, stat, distribution, disclosure(translate('Ver contagens por faixa', 'View counts by bin'), details));
  selectFeature();
  hidePending(['calibration-v41', 'shap-v41']);
}

async function stabilityExplorer(scoreBins, monitoring) {
  const line = await loadCreditLine();
  const host = document.querySelector('[data-result="stability"]');
  const available = Object.keys(monitoring?.bins ?? {}).filter((name) => name !== 'score');
  const variables = available.length ? available : (monitoring?.psi ?? []).map(([name]) => name);
  const feature = choice(translate('Variável', 'Feature'), [
    ...variables.map((name) => [name, name]),
    ['score', translate('Score calibrado', 'Calibrated score')],
  ]);
  if (!available.length) feature.select.value = 'score';
  const view = choice(translate('Exibir', 'Show'), [
    ['distribution', translate('Distribuições', 'Distributions')],
    ['delta', translate('Diferença por faixa', 'Difference by bin')],
  ]);
  const plotHost = node('div');
  const psi = node('p', null, { class: 'credit-measure', 'aria-live': 'polite' });
  const tableHost = node('div');
  const details = disclosure(translate('Ver cortes e proporções por faixa', 'View cutoffs and shares by bin'), tableHost);
  const approximate = scoreBins ? referenceScoreBins(scoreBins) : null;
  const render = () => {
    const name = feature.select.value;
    const isScore = name === 'score';
    const exact = monitoring?.bins?.[name];
    const data = exact ?? (isScore ? approximate : null);
    const value = isScore ? monitoring?.scorePsi : monitoring?.psi?.find(([key]) => key === name)?.[1];
    psi.textContent = value == null ? translate('Sem PSI publicado para esta variável.', 'No published PSI for this feature.') : `PSI (V5) ${metric(value)}`;
    view.wrapper.hidden = !data;
    details.hidden = !data;
    if (!data) {
      plotHost.replaceChildren(node('p', translate(
        'Faltam as contagens por faixa das duas amostras para esta variável (v5_stability_bins.csv).',
        'This feature still needs bin counts for both samples (v5_stability_bins.csv).',
      ), { class: 'credit-source' }));
      return;
    }
    const { cuts, counts } = data;
    const n = counts.length;
    const totals = counts.reduce(([a, b], [r, e]) => [a + r, b + e], [0, 0]);
    const shares = counts.map(([r, e]) => [r / totals[0], e / totals[1]]);
    const ref = translate('Desenvolvimento', 'Development');
    const title = translate('Figura 7. Em quais faixas a proporção muda?', 'Figure 7. Which bins change in share?');
    const axis = translate('Faixa definida no desenvolvimento', 'Development-defined bin');
    const note = exact
      ? translate('Fonte: v5_stability_bins.csv · Limites comuns às duas amostras. Valores ausentes em faixa separada.', 'Source: v5_stability_bins.csv · Shared cutoffs across the two samples. Missing values have a separate bin.')
      : translate('V4 · Cortes por decil aproximados na grade de 1 p.p. do desenvolvimento OOF. As contagens são exatas nesses cortes. O PSI acima usa os quantis da V5.', 'V4 · Approximate decile cutoffs on the OOF development 1 pp grid. Counts are exact at these cutoffs. The PSI above uses V5 quantiles.');
    const xTicks = shares.map((_, i) => [
      (i + .5) / n,
      exact && i === n - 1 ? translate('Nulos', 'Missing') : number.format(i + 1),
    ]);
    const bars = (values) => values.map((v, i) => [i / n, (i + 1) / n, v]);
    const delta = shares.map(([r, e]) => 100 * (e - r));
    let chart;
    if (view.select.value === 'delta') {
      const max = Math.max(...delta.map(Math.abs), .5);
      chart = plot(title, axis, translate('Diferença (p.p.)', 'Difference (pp)'),
        [{ name: `Holdout − ${ref}`, bars: bars(delta) }], { xTicks, yMax: max, yMin: -max, note });
    } else {
      const series = [ref, 'Holdout'].map((label, column) => ({
        name: label, points: bars(shares.map((pair) => pair[column])).flatMap(([a, b, v]) => [[a, v], [b, v]]),
      }));
      chart = plot(title, axis, translate('Proporção por faixa', 'Share per bin'), series,
        { line, xTicks, yMax: Math.max(...shares.flat(), .01), yPercent: true, note });
    }
    const format = isScore ? percent : new Intl.NumberFormat(document.documentElement.lang, { maximumSignificantDigits: 8 }).format;
    const intervals = counts.map((_, i) => {
      const lower = cuts[i - 1] == null ? (isScore ? percent(0) : '−∞') : format(cuts[i - 1]);
      const upper = cuts[i] == null ? (isScore ? percent(1) : '+∞') : format(cuts[i]);
      return exact && i === n - 1 ? translate('Nulos', 'Missing')
        : `${number.format(i + 1)} · [${lower}; ${upper}${isScore && i === cuts.length ? ']' : ')'}`;
    });
    attachBinReader(chart, intervals, shares, counts, ref);
    const notes = [];
    if (exact?.exploratory) notes.push(translate(
      'Análise exploratória. Os totais coincidem com os da V5, mas o CSV agregado não confirma a identidade das linhas do split. Esta comparação não mede drift temporal.',
      'Exploratory analysis. Totals match V5, but the aggregate CSV cannot confirm row membership in the split. This comparison does not measure temporal drift.',
    ));
    if (name === 'DAYS_EMPLOYED') notes.push(translate(
      'DAYS_EMPLOYED usa a codificação original em dias. O valor sentinela 365.243 permanece na faixa numérica, separado dos nulos do CSV.',
      'DAYS_EMPLOYED uses the original day encoding. The 365,243 sentinel stays in the numeric bin, separate from CSV missing values.',
    ));
    plotHost.replaceChildren(chart, ...notes.map((text) => node('p', text, { class: 'credit-source' })));
    tableHost.replaceChildren(table(translate('Proporções e diferenças', 'Shares and differences'),
      [translate('Faixa', 'Bin'), ref, 'Holdout', 'Δ (pp)'],
      shares.map(([r, e], i) => [intervals[i], `${percent(r)} (n = ${number.format(counts[i][0])})`,
        `${percent(e)} (n = ${number.format(counts[i][1])})`, metric(delta[i])])));
  };
  view.select.addEventListener('change', render);
  feature.select.addEventListener('change', render);
  const controls = node('div', null, { class: 'credit-choices' });
  controls.append(feature.wrapper, view.wrapper);
  host.append(controls, psi, plotHost, details);
  render();
}
