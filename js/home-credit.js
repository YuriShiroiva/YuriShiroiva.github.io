const creditChart = document.querySelector('[data-credit-simulator]');
const probabilityInput = creditChart.querySelector('#credit-probability');
const missedInput = creditChart.querySelector('#credit-missed');
const falseInput = creditChart.querySelector('#credit-false');
const creditControls = creditChart.querySelector('.credit-controls');
const costFormat = new Intl.NumberFormat(document.documentElement.lang, {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});
const thresholdFormat = new Intl.NumberFormat(document.documentElement.lang, {
  style: 'percent',
  maximumFractionDigits: 2,
});

function updateCreditChart() {
  const probability = Number(probabilityInput.value) / 100;
  const missedCost = Number(missedInput.value);
  const falseCost = Number(falseInput.value);
  const flagLoss = (1 - probability) * falseCost;
  const passLoss = probability * missedCost;
  const maxLoss = Math.max(flagLoss, passLoss);

  creditChart.querySelector('[data-credit-probability-value]').textContent = thresholdFormat.format(probability);
  creditChart.querySelector('[data-credit-missed-value]').textContent = missedCost;
  creditChart.querySelector('[data-credit-false-value]').textContent = falseCost;
  creditChart.querySelector('[data-credit-flag-value]').textContent = costFormat.format(flagLoss);
  creditChart.querySelector('[data-credit-pass-value]').textContent = costFormat.format(passLoss);
  creditChart.querySelector('[data-credit-threshold]').textContent = thresholdFormat.format(falseCost / (falseCost + missedCost));
  creditChart.querySelector('[data-credit-flag]').style.width = (100 * flagLoss / maxLoss) + '%';
  creditChart.querySelector('[data-credit-pass]').style.width = (100 * passLoss / maxLoss) + '%';
}

creditControls.addEventListener('input', updateCreditChart);
updateCreditChart();
creditControls.hidden = false;

const resultsUrl = new URL('../assets/projects/home-credit/results.json', document.currentScript.src);
const english = document.documentElement.lang.startsWith('en');
const translate = (pt, en) => english ? en : pt;
const number = new Intl.NumberFormat(document.documentElement.lang);
const decimal = new Intl.NumberFormat(document.documentElement.lang, {
  minimumFractionDigits: 4, maximumFractionDigits: 4,
});
const percent = (value) => value == null ? '—' : thresholdFormat.format(value);
const metric = (value) => value == null ? '—' : decimal.format(value);
const palette = ['#5535a1', '#087365', '#a44422', '#175f99', '#923979'];
const dashStyles = ['', '6 3', '2 3', '9 3 2 3', '12 4'];

function node(tag, text, attrs = {}) {
  const element = document.createElement(tag);
  if (text != null) element.textContent = text;
  Object.entries(attrs).forEach(([key, value]) => element.setAttribute(key, value));
  return element;
}

function svgNode(tag, attrs, text) {
  const element = document.createElementNS('http://www.w3.org/2000/svg', tag);
  Object.entries(attrs).forEach(([key, value]) => element.setAttribute(key, value));
  if (text != null) element.textContent = text;
  return element;
}

function table(title, headings, rows) {
  const wrap = node('div', null, {
    class: 'credit-scroll', tabindex: '0', role: 'region', 'aria-label': title,
  });
  const grid = node('table', null, { class: 'credit-table' });
  grid.append(node('caption', title));
  const head = grid.createTHead().insertRow();
  headings.forEach((heading) => head.append(node('th', heading, { scope: 'col' })));
  const body = grid.createTBody();
  rows.forEach(([name, ...values]) => {
    const row = body.insertRow();
    row.append(node('th', name, { scope: 'row' }));
    values.forEach((value) => {
      const cell = row.insertCell();
      if (value instanceof HTMLElement) cell.append(value);
      else cell.textContent = value;
    });
  });
  wrap.append(grid);
  return wrap;
}

function barTable(title, heading, records) {
  const maximum = Math.max(...records.map(([, value]) => value ?? 0), Number.EPSILON);
  return table(title, [translate('Variável', 'Feature'), heading], records.map(([name, value]) => {
    const label = node('span', metric(value), { class: 'credit-bar-cell' });
    if (Number.isFinite(value)) {
      label.append(node('meter', null, { min: 0, max: maximum, value, 'aria-hidden': 'true' }));
    }
    return [name, label];
  }));
}

function plot(title, xLabel, yLabel, series, yMax = 1, marker = null) {
  const figure = node('figure', null, { class: 'credit-plot' });
  figure.append(node('figcaption', title));
  const svg = svgNode('svg', {
    viewBox: '0 0 460 255', role: 'img', 'aria-label': `${title}. X: ${xLabel}. Y: ${yLabel}.`,
  });
  const x = (value) => 64 + 368 * value;
  const y = (value) => 204 - 182 * value / yMax;
  for (const fraction of [0, .25, .5, .75, 1]) {
    const yPos = y(fraction * yMax);
    const xPos = x(fraction);
    svg.append(
      svgNode('path', { d: `M64 ${yPos}H432 M${xPos} 22V204`, stroke: '#e4dfed', fill: 'none' }),
      svgNode('text', { x: 57, y: yPos + 4, 'text-anchor': 'end' }, number.format(Number((fraction * yMax).toFixed(3)))),
      svgNode('text', { x: xPos, y: 221, 'text-anchor': 'middle' }, percent(fraction)),
    );
  }
  svg.append(
    svgNode('text', { x: 248, y: 246, 'text-anchor': 'middle' }, xLabel),
    svgNode('text', { x: 13, y: 114, transform: 'rotate(-90 13 114)', 'text-anchor': 'middle' }, yLabel),
  );
  const legend = node('ul', null, { class: 'credit-keys' });
  series.forEach(({ name, points, reference }, index) => {
    const color = reference ? '#6a6178' : palette[index % palette.length];
    const dash = reference ? '4 5' : dashStyles[index % dashStyles.length];
    svg.append(svgNode('polyline', {
      points: points.map(([a, b]) => `${x(a)},${y(b)}`).join(' '),
      stroke: color, 'stroke-width': 2.4, 'stroke-dasharray': dash, fill: 'none',
    }));
    const key = node('li', null);
    key.append(node('span', null, {
      style: `--key-color:${color};border-top-style:${dash ? 'dashed' : 'solid'}`, 'aria-hidden': 'true',
    }), document.createTextNode(name));
    legend.append(key);
  });
  if (marker) svg.append(svgNode('circle', { cx: x(marker[0]), cy: y(marker[1]), r: 4, fill: palette[0] }));
  figure.append(svg, legend);
  return figure;
}

function artifactCharts(host, files = []) {
  const descriptions = {
    'shap_summary.png': ['SHAP Summary Plot', translate('Dispersão das contribuições SHAP por variável no holdout.', 'Distribution of SHAP contributions by feature in the holdout.')],
    'shap_waterfall.png': ['SHAP Waterfall', translate('Contribuições SHAP para uma observação do holdout.', 'SHAP contributions for a holdout observation.')],
    'population_distributions.png': [translate('Distribuições por população', 'Population distributions'), translate('Distribuições de desenvolvimento e holdout nas mesmas faixas.', 'Development and holdout distributions on common bins.')],
  };
  files.filter((file) => Object.hasOwn(descriptions, file)).forEach((file) => {
    const [title, alt] = descriptions[file];
    const figure = node('figure', null, { class: 'credit-plot' });
    figure.append(node('figcaption', title));
    figure.append(node('img', null, { src: new URL('charts/' + file, resultsUrl).href, loading: 'lazy', decoding: 'async', alt }));
    host.append(figure);
  });
}

function runLabel(run) {
  const modes = {
    fast: 'FAST_MODE',
    full: translate('execução completa', 'full run'),
    unknown: translate('modo não registrado no CSV', 'mode unrecorded in CSV'),
  };
  const sample = run.sampleSize == null ? '' : ` · holdout n = ${number.format(run.sampleSize)}`;
  return `${run.run} · ${modes[run.mode]}${sample}`;
}

function renderBaseline(run) {
  const host = document.querySelector('[data-notebook-state="1"]').closest('li');
  host.append(table(translate('Validação estratificada da V1', 'V1 stratified validation'),
    ['Fold', 'ROC-AUC', 'Average Precision'],
    run.folds.map(([fold, roc, ap]) => [number.format(fold), metric(roc), metric(ap)])));
  showEvidence(1, run, []);
}

function renderFeatures(run) {
  const host = document.querySelector('[data-notebook-state="2"]').closest('li');
  const names = {
    application_baseline: translate('Apenas solicitação', 'Application only'),
    application_plus_history: translate('Solicitação e históricos', 'Application and history'),
  };
  host.append(table(translate('Comparação OOF da V2', 'V2 OOF comparison'),
    [translate('Conjunto de atributos', 'Feature set'), 'ROC-AUC', translate('Atributos', 'Features')],
    run.experiments.map(([name, roc, features]) => [names[name] ?? name, metric(roc), number.format(features)])));
  showEvidence(2, run, []);
}

function renderComparison(run) {
  const fields = ['rocAuc', 'averagePrecision', 'brier'];
  const best = [Math.max, Math.max, Math.min].map((choose, index) =>
    choose(...run.models.map((model) => model[fields[index]])));
  const tableBody = document.querySelector('[data-result="models"]');
  const fragment = document.createDocumentFragment();
  run.models.forEach((model) => {
    const row = fragment.appendChild(node('tr'));
    row.append(node('th', model.name, { scope: 'row' }));
    fields.forEach((key, index) => {
      const cell = row.insertCell();
      cell.textContent = metric(model[key]);
      if (model[key] === best[index]) {
        cell.className = 'credit-best';
        cell.append(node('span', translate('Melhor estimativa', 'Best estimate')));
      }
    });
  });
  const base = translate('Referência', 'Reference');
  const curves = document.querySelector('[data-result="roc"]');
  curves.append(node('p', runLabel(run)), plot('ROC Curve', 'FPR', 'Recall', [
    ...run.models.map(({ name, roc }) => ({ name, points: roc })),
    { name: base, points: [[0, 0], [1, 1]], reference: true },
  ]), plot('Precision–Recall Curve', 'Recall', 'Precision', [
    ...run.models.map(({ name, pr }) => ({ name, points: pr })),
    { name: `${base} · ${percent(run.prevalence)}`, points: [[0, run.prevalence], [1, run.prevalence]], reference: true },
  ]), metricComparison(run.models));
  tableBody.replaceChildren(fragment);
  const meta = document.querySelector('[data-performance-meta]');
  meta.textContent = meta.textContent.replace(
    translate(' Tamanho observado pendente.', ' Observed sample size pending.'),
    ` ${runLabel(run)} · ${translate('prevalência', 'prevalence')} ${percent(run.prevalence)}.`,
  );
  showEvidence(3, run, ['models', 'roc']);
}

function metricComparison(models) {
  const valueWithBar = (value) => {
    const label = node('span', metric(value), { class: 'credit-bar-cell' });
    label.append(node('meter', null, { min: 0, max: 1, value, 'aria-hidden': 'true' }));
    return label;
  };
  return table(translate('Discriminação por modelo', 'Discrimination by model'),
    [translate('Modelo', 'Model'), 'ROC-AUC', 'Average Precision'],
    models.map(({ name, rocAuc, averagePrecision }) => [name, valueWithBar(rocAuc), valueWithBar(averagePrecision)]));
}

function renderCalibration(run) {
  const methods = { isotonic: translate('isotônica', 'isotonic'), sigmoid: translate('sigmoide', 'sigmoid') };
  const method = methods[run.method] ? ` (${methods[run.method]})` : '';
  const variants = run.variants.map((variant) => ({
    ...variant, name: variant.key === 'raw' ? translate('Blend bruto', 'Raw blend') : translate('Blend calibrado', 'Calibrated blend') + method,
  }));
  const host = document.querySelector('[data-result="calibration"]');
  host.append(node('p', runLabel(run)), plot(
    'Calibration Curve', translate('Probabilidade média', 'Mean probability'), translate('Frequência observada', 'Observed frequency'),
    [...variants.map(({ name, curve }) => ({ name, points: curve })),
      { name: translate('Calibração ideal', 'Ideal calibration'), points: [[0, 0], [1, 1]], reference: true }],
  ), table(translate('Métricas no holdout da V4', 'V4 holdout metrics'),
    [translate('Variante', 'Variant'), 'ROC-AUC', 'Average Precision', 'Brier Score', 'Log Loss'],
    variants.map(({ name, rocAuc, averagePrecision, brier, logLoss }) =>
      [name, metric(rocAuc), metric(averagePrecision), metric(brier), metric(logLoss)])));
  const calibrationBins = node('details', null, { class: 'credit-plot' });
  calibrationBins.append(node('summary', translate('Valores por faixa da curva', 'Calibration curve bin values')));
  variants.forEach(({ name, curve }) => {
    calibrationBins.append(table(name,
      [translate('Faixa', 'Bin'), translate('Probabilidade média', 'Mean probability'), translate('Frequência observada', 'Observed frequency')],
      curve.map(([predicted, observed], index) => [index + 1, percent(predicted), percent(observed)])));
  });
  host.append(calibrationBins);
  const shap = document.querySelector('[data-result="shap"]');
  shap.append(node('p', run.run), barTable('SHAP Feature Importance', 'mean |SHAP|', run.shap));
  artifactCharts(shap, run.charts);
  if (!run.charts?.includes('shap_summary.png')) {
    shap.append(node('p', translate('Summary plot pendente de exportação.', 'Summary plot awaiting export.'), { class: 'credit-empty' }));
  }
  if (!run.charts?.includes('shap_waterfall.png')) {
    shap.append(node('p', translate('Waterfall opcional, aguardando um exemplo publicável.', 'Optional waterfall awaiting a publishable example.'), { class: 'credit-empty' }));
  }
  renderDecision(run);
  showEvidence(4, run, ['shap', 'calibration', 'decision']);
}

function renderMonitoring(run) {
  const host = document.querySelector('[data-result="monitoring"]');
  const segments = { 'até 30': translate('até 30', '30 or younger'), 'mais de 60': translate('mais de 60', 'over 60') };
  host.append(node('p', `${runLabel(run)} · ${translate('desenvolvimento', 'development')} n = ${number.format(run.referenceSize)} · PSI score = ${metric(run.scorePsi)}`),
    barTable(translate('PSI por variável', 'PSI by feature'), 'PSI', run.psi),
    table(`${translate('Segmentos', 'Segments')} · ${run.segmentFeature} · ${translate('limiar fixo', 'fixed threshold')} ${percent(run.threshold)}`,
      [translate('Grupo', 'Group'), 'n', translate('Prevalência', 'Prevalence'), 'ROC-AUC', 'AP', 'Brier', translate('Sinalizados', 'Flagged'), 'Recall', 'FPR'],
      run.segments.map(([name, n, prevalence, roc, ap, brier, flagged, recall, fpr]) =>
        [segments[name] ?? name, number.format(n), percent(prevalence), metric(roc), metric(ap), metric(brier), percent(flagged), percent(recall), percent(fpr)])),
    table(translate('Bootstrap percentil de 95% no holdout', '95% percentile bootstrap on the holdout'),
      [translate('Métrica', 'Metric'), '2.5%', translate('Mediana', 'Median'), '97.5%'],
      run.intervals.map(([name, ...values]) => [name, ...values.map(metric)])));
  if (run.quality) {
    const { features, typeMismatches, missingAlerts, topMissingChanges } = run.quality;
    host.append(node('p', translate(
      `Qualidade dos dados: ${number.format(features)} variáveis, ${number.format(typeMismatches)} divergências de tipo e ${number.format(missingAlerts)} alertas de variação de nulos de pelo menos 5 p.p.`,
      `Data quality: ${number.format(features)} features, ${number.format(typeMismatches)} type mismatches, and ${number.format(missingAlerts)} missingness alerts at a 5 pp threshold.`,
    )), table(translate('Maiores variações de nulos', 'Largest missingness changes'),
      [translate('Variável', 'Feature'), translate('Desenvolvimento', 'Development'), 'Holdout', 'Δ (pp)'],
      topMissingChanges.map(([name, dev, hold, delta]) => [name, percent(dev), percent(hold), metric(delta)])));
  }
  artifactCharts(host, run.charts);
  if (!run.charts?.includes('population_distributions.png')) {
    host.append(node('p', translate('Distribuições por população pendentes de exportação.', 'Population distributions awaiting export.'), { class: 'credit-empty' }));
  }
  showEvidence(5, run, ['monitoring']);
}

function decisionSummary(row, falseCost, missedCost) {
  const [threshold, tp, fp, tn, fn] = row;
  const n = tp + fp + tn + fn;
  return {
    threshold, tp, fp, tn, fn, n,
    precision: tp + fp ? tp / (tp + fp) : null,
    recall: tp / (tp + fn),
    fpr: fp / (fp + tn),
    flagRate: (tp + fp) / n,
    cost: (falseCost * fp + missedCost * fn) / n,
  };
}

function decisionTables(summary, title) {
  const { tp, fp, tn, fn, precision, recall, fpr, flagRate, cost } = summary;
  const yes = translate('Sinalizado', 'Flagged');
  const no = translate('Sem alerta', 'Unflagged');
  const cell = (count, label) => `${number.format(count)} (${label})`;
  return [
    table(title, [translate('Classe observada', 'Observed class'), yes, no], [
      [translate('Com dificuldade', 'Repayment difficulty'), cell(tp, 'TP'), cell(fn, 'FN')],
      [translate('Sem dificuldade', 'No repayment difficulty'), cell(fp, 'FP'), cell(tn, 'TN')],
    ]),
    table(translate('Indicadores no limiar', 'Threshold indicators'),
      [translate('Indicador', 'Indicator'), translate('Valor', 'Value')], [
        ['Precision', percent(precision)], ['Recall', percent(recall)], ['FPR', percent(fpr)],
        [translate('Taxa sinalizada', 'Flag rate'), percent(flagRate)],
        [translate('Custo por solicitação', 'Cost per application'), metric(cost)],
      ]),
  ];
}

function decisionControl(id, name, min, max, value) {
  const label = node('label', name, { for: id });
  const output = node('output', null, { for: id });
  const input = node('input', null, { type: 'range', id, min, max, value });
  label.append(document.createTextNode(' '), output, input);
  return { label, output, input };
}

function renderDecision(run) {
  const host = document.querySelector('[data-result="decision"]');
  const { development, holdout } = run.decision;
  const controls = node('div', null, { class: 'credit-controls' });
  const threshold = decisionControl('credit-dev-threshold', translate('Limiar exploratório', 'Exploratory threshold'), 1, 99, Math.round(holdout[0] * 100));
  const falseCost = decisionControl('credit-dev-fp', translate('Custo de FP', 'FP cost'), 1, 20, 1);
  const missedCost = decisionControl('credit-dev-fn', translate('Custo de FN', 'FN cost'), 1, 20, 10);
  controls.append(threshold.label, falseCost.label, missedCost.label);
  const status = node('p', null, { role: 'status' });
  const dynamic = node('div');
  const render = () => {
    const index = Number(threshold.input.value) - 1;
    const fp = Number(falseCost.input.value);
    const fn = Number(missedCost.input.value);
    const summaries = development.map((row) => decisionSummary(row, fp, fn));
    const current = summaries[index];
    const optimum = summaries.reduce((best, point) => point.cost < best.cost ? point : best);
    threshold.output.value = percent(current.threshold);
    falseCost.output.value = fp;
    missedCost.output.value = fn;
    status.textContent = `${translate('Menor custo na grade de desenvolvimento', 'Lowest cost on development grid')}: ${percent(optimum.threshold)} · ${metric(optimum.cost)}`;
    const points = summaries.map(({ threshold: value, cost }) => [value, cost]);
    dynamic.replaceChildren(...decisionTables(current, translate('Matriz no desenvolvimento', 'Development confusion matrix')), plot(
      translate('Custo por limiar no desenvolvimento', 'Cost by threshold on development'),
      translate('Limiar', 'Threshold'), translate('Custo por solicitação', 'Cost per application'),
      [{ name: translate('Desenvolvimento', 'Development'), points }],
      Math.max(...summaries.map(({ cost }) => cost), .001), [current.threshold, current.cost],
    ));
  };
  controls.addEventListener('input', render);
  render();
  host.append(node('p', `${run.run} · ${translate('desenvolvimento', 'development')} n = ${number.format(decisionSummary(development[0], 1, 10).n)}`),
    controls, status, dynamic,
    node('p', `${runLabel(run)} · ${translate('limiar congelado', 'frozen threshold')} ${percent(holdout[0])} · FP = 1 · FN = 10`),
    ...decisionTables(decisionSummary(holdout, 1, 10), translate('Matriz no holdout independente', 'Independent holdout confusion matrix')));
}

function showEvidence(version, run, panels) {
  const notebookState = document.querySelector(`[data-notebook-state="${version}"]`);
  notebookState.textContent = `${translate('Resultados importados', 'Imported results')} · ${runLabel(run)}`;
  panels.forEach((panel) => { document.querySelector(`[data-empty="${panel}"]`).hidden = true; });
}

async function loadResults() {
  if (resultsUrl.protocol === 'file:') return;
  try {
    const response = await fetch(resultsUrl);
    if (!response.ok) return;
    const data = await response.json();
    if (data.schemaVersion !== 1) return;
    const panels = [
      ['v1', renderBaseline], ['v2', renderFeatures], ['v3', renderComparison],
      ['v4', renderCalibration], ['v5', renderMonitoring],
    ];
    for (const [key, render] of panels) {
      if (data[key]) {
        try { render(data[key]); }
        catch (error) { console.warn('Invalid Home Credit results:', key, error); }
      }
    }
  } catch {
    // The static page already provides the pending state.
  }
}

loadResults();
