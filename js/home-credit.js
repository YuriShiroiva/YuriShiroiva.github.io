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
  const threshold = falseCost / (falseCost + missedCost);

  creditChart.querySelector('[data-credit-probability-value]').textContent = thresholdFormat.format(probability);
  creditChart.querySelector('[data-credit-missed-value]').textContent = missedCost;
  creditChart.querySelector('[data-credit-false-value]').textContent = falseCost;
  creditChart.querySelector('[data-credit-flag-value]').textContent = costFormat.format(flagLoss);
  creditChart.querySelector('[data-credit-pass-value]').textContent = costFormat.format(passLoss);
  creditChart.querySelector('[data-credit-threshold]').textContent = thresholdFormat.format(threshold);
  creditChart.querySelector('[data-theory-plot]').replaceChildren(plot(
    translate('Perda esperada por solicitação', 'Expected loss per application'),
    translate('Probabilidade de dificuldade', 'Probability of repayment difficulty'),
    translate('Perda (unidades de custo)', 'Loss (cost units)'),
    [
      { name: translate('Sinalizar risco', 'Flag for review'), points: [[0, falseCost], [1, 0]] },
      { name: translate('Seguir sem alerta', 'Proceed without a flag'), points: [[0, 0], [1, missedCost]] },
    ],
    { yMax: Math.max(falseCost, missedCost), marker: [probability, flagLoss], alternateMarker: [probability, passLoss] },
  ));
}

const scriptUrl = document.currentScript.src;
const resultsUrl = new URL('../assets/projects/home-credit/results.json', scriptUrl);
const english = document.documentElement.lang.startsWith('en');
const translate = (pt, en) => english ? en : pt;
const number = new Intl.NumberFormat(document.documentElement.lang);
const decimal = new Intl.NumberFormat(document.documentElement.lang, {
  minimumFractionDigits: 4, maximumFractionDigits: 4,
});
const percent = (value) => value == null ? '—' : thresholdFormat.format(value);
const metric = (value) => value == null ? '—' : decimal.format(value);
const palette = ['#285c74', '#9a542d', '#3d7261', '#64497c', '#62693b'];
const dashStyles = ['', '6 3', '2 3', '9 3 2 3', '12 4'];
const plotArea = { left: 64, right: 432, top: 22, bottom: 204 };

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

function plot(title, xLabel, yLabel, series, options = {}) {
  const { xMax = 1, yMax = 1, yMin = 0, marker, alternateMarker, note, yPercent, inspect } = options;
  const figure = node('figure', null, { class: 'credit-plot' });
  figure.append(node('figcaption', title));
  const svg = svgNode('svg', {
    viewBox: '0 0 460 255', role: 'img', 'aria-label': `${title}. X: ${xLabel}. Y: ${yLabel}.`,
  });
  const { left, right, top, bottom } = plotArea;
  const x = (value) => left + (right - left) * value / xMax;
  const y = (value) => bottom - (bottom - top) * (value - yMin) / (yMax - yMin);
  for (const fraction of [0, .25, .5, .75, 1]) {
    const value = yMin + fraction * (yMax - yMin);
    const yPos = y(value);
    svg.append(
      svgNode('path', { d: `M${left} ${yPos}H${right}`, stroke: '#d5d9d8', fill: 'none' }),
      svgNode('text', { x: 57, y: yPos + 4, 'text-anchor': 'end' }, yPercent || options.yMax == null ? percent(value) : number.format(Number(value.toFixed(3)))),
    );
  }
  const ticks = options.xTicks ?? [0, .25, .5, .75, 1].map((value) => [value * xMax, percent(value * xMax)]);
  ticks.forEach(([value, label]) => svg.append(svgNode('text', { x: x(value), y: 221, 'text-anchor': 'middle' }, label)));
  svg.append(
    svgNode('text', { x: 248, y: 246, 'text-anchor': 'middle' }, xLabel),
    svgNode('text', { x: 13, y: 114, transform: 'rotate(-90 13 114)', 'text-anchor': 'middle' }, yLabel),
  );
  const legend = node('ul', null, { class: 'credit-keys' });
  const inspectionColor = series[0].color ?? palette[0];
  series.forEach(({ name, points, reference, bars, color: seriesColor }, index) => {
    const color = seriesColor ?? (reference ? '#60676b' : palette[index % palette.length]);
    const dash = reference ? '4 5' : dashStyles[index % dashStyles.length];
    if (bars) {
      const baseline = y(0);
      bars.forEach(([start, end, value]) => svg.append(svgNode('rect', {
        x: x(start), y: Math.min(baseline, y(value)), width: Math.max(.35, x(end) - x(start) - .4),
        height: Math.abs(y(value) - baseline), fill: color,
      })));
    } else {
      const stroke = { stroke: color, 'stroke-width': 2.4, 'stroke-dasharray': dash, fill: 'none' };
      svg.append(options.line
        ? svgNode('path', { ...stroke, class: 'credit-data-series', d: options.line(([a]) => x(a), ([, b]) => y(b))(points) })
        : svgNode('polyline', { ...stroke, points: points.map(([a, b]) => `${x(a)},${y(b)}`).join(' ') }));
    }
    const key = node('li', null);
    key.append(node('span', null, {
      style: `--key-color:${color};border-top-style:${dash ? 'dashed' : 'solid'}`, 'aria-hidden': 'true',
    }), document.createTextNode(name));
    legend.append(key);
  });
  if (marker) svg.append(svgNode('circle', { cx: x(marker[0]), cy: y(marker[1]), r: 4, fill: palette[0] }));
  if (alternateMarker) svg.append(svgNode('circle', { cx: x(alternateMarker[0]), cy: y(alternateMarker[1]), r: 4, fill: palette[1] }));
  figure.append(svg, legend);
  if (inspect && series[0].points?.length) {
    const description = ([a, b]) => `${series[0].name} · ${xLabel} ${percent(a)} · ${yLabel} ${percent(b)}`;
    attachPointReader(figure, svg, series[0].points, x, y, description, inspectionColor, xMax);
  }
  if (note) figure.append(node('p', note, { class: 'credit-source' }));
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
  const host = document.querySelector('[data-result="baseline"]');
  host.append(table(translate('Validação estratificada da V1', 'V1 stratified validation'),
    ['Fold', 'ROC-AUC', 'Average Precision'],
    run.folds.map(([fold, roc, ap]) => [number.format(fold), metric(roc), metric(ap)])));
}

function renderFeatures(run) {
  const host = document.querySelector('[data-result="features"]');
  const names = {
    application_baseline: translate('Apenas solicitação', 'Application only'),
    application_plus_history: translate('Solicitação e históricos', 'Application and history'),
  };
  host.append(table(translate('Comparação OOF da V2', 'V2 OOF comparison'),
    [translate('Conjunto de atributos', 'Feature set'), 'ROC-AUC', translate('Atributos', 'Features')],
    run.experiments.map(([name, roc, features]) => {
      const score = node('span', metric(roc), { class: 'credit-bar-cell' });
      score.append(node('meter', null, { min: 0, max: 1, value: roc, 'aria-hidden': 'true' }));
      return [names[name] ?? name, score, number.format(features)];
    })));
}

function loadCreditLine() {
  return import(new URL('vendor/d3-shape/src/line.js', scriptUrl)).then((module) => module.default).catch(() => null);
}

async function renderComparison(run) {
  if (!Array.isArray(run.models) || run.models.length !== 5 || !run.models.every(
    ({ roc, pr, rocAuc, averagePrecision }) => validCurve(roc) && validCurve(pr)
      && [rocAuc, averagePrecision].every(unitValue),
  )) throw new Error('Invalid V3 curves or metrics');
  const line = await loadCreditLine();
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
  const control = choice(translate('Modelo', 'Model'), run.models.map((model) => [model.name, model.name]));
  const stats = node('p', null, { class: 'credit-measure', 'aria-live': 'polite' });
  const pair = node('div', null, { class: 'credit-chart-pair' });
  const render = () => {
    const model = run.models.find(({ name }) => name === control.select.value);
    stats.textContent = `ROC-AUC ${metric(model.rocAuc)} · Average Precision ${metric(model.averagePrecision)}`
      + (model.brier == null ? '' : ` · Brier Score ${metric(model.brier)}`);
    pair.replaceChildren(
      plot(translate('Figura 2. Quanto recall ganhamos com mais falsos positivos?', 'Figure 2. How much recall do more false positives buy?'), translate('Taxa de falsos positivos', 'False-positive rate'), 'Recall', [
        { name: model.name, points: model.roc }, { name: base, points: [[0, 0], [1, 1]], reference: true },
      ], { line, inspect: true, note: translate('V3 · ROC no holdout. A diagonal indica uma ordenação aleatória.', 'V3 · Holdout ROC. The diagonal indicates random ranking.') }),
      plot(translate('Figura 3. Quanto de precisão mantemos ao aumentar o recall?', 'Figure 3. How much precision remains as recall rises?'), 'Recall', translate('Precisão', 'Precision'), [
        { name: model.name, points: model.pr },
        { name: `${base} · ${percent(run.prevalence)}`, points: [[0, run.prevalence], [1, run.prevalence]], reference: true },
      ], { line, inspect: true, note: translate('V3 · Precision–Recall no holdout. A referência é a prevalência positiva.', 'V3 · Holdout precision–recall. Positive-class prevalence is the reference.') }),
    );
  };
  control.select.addEventListener('change', render);
  curves.append(control.wrapper, stats, pair);
  render();
  tableBody.replaceChildren(fragment);
  const meta = document.querySelector('[data-performance-meta]');
  meta.textContent = meta.textContent.replace(
    translate(' Tamanho observado pendente.', ' Observed sample size pending.'),
    ` ${runLabel(run)} · ${translate('prevalência', 'prevalence')} ${percent(run.prevalence)}.`,
  );
  hidePending(['models', 'roc']);
}

function renderCalibration(run) {
  if (!Array.isArray(run.variants) || !run.variants.some(({ key }) => key === 'raw') || !run.variants.every(
    ({ curve, brier, logLoss }) => validCurve(curve) && unitValue(brier) && Number.isFinite(logLoss) && logLoss >= 0,
  )) throw new Error('Invalid V4 calibration curves or metrics');
  const names = {
    raw: translate('Blend sem calibração', 'Uncalibrated blend'),
    sigmoid: translate('Calibração sigmoide', 'Sigmoid calibration'),
    isotonic: translate('Calibração isotônica', 'Isotonic calibration'),
    calibrated: translate('Blend calibrado', 'Calibrated blend'),
  };
  const variants = run.variants.map((variant) => ({
    ...variant, key: variant.key === 'calibrated' ? run.method ?? 'calibrated' : variant.key,
  }));
  const options = ['raw', 'sigmoid', 'isotonic'];
  if (variants.some(({ key }) => key === 'calibrated')) options.push('calibrated');
  const host = document.querySelector('[data-result="calibration"]');
  const controls = choice(translate('Previsões', 'Predictions'), options.map((key) => [key, names[key]]));
  const limit = Math.max(.2, Math.ceil(Math.max(...variants.flatMap(({ curve }) => curve.flat())) * 5) / 5);
  const stats = node('p', null, { class: 'credit-measure', 'aria-live': 'polite' });
  const figureHost = node('div', null, { class: 'credit-calibration-figure' });
  const render = () => {
    const key = controls.select.value;
    const result = variants.find((variant) => variant.key === key);
    if (!result) {
      stats.textContent = '';
      figureHost.replaceChildren(node('p', translate(
        'Falta a exportação desta variante para o mesmo holdout (v4_holdout_calibration_variants.csv).',
        'This variant still needs an export for the same holdout (v4_holdout_calibration_variants.csv).',
      ), { class: 'credit-source' }));
      return;
    }
    const name = names[key];
    const { curve, brier, logLoss } = result;
    stats.textContent = `Brier Score ${metric(brier)} · Log Loss ${metric(logLoss)}`;
    const chart = plot(translate('Figura 4. A frequência observada acompanha a probabilidade prevista?', 'Figure 4. Does observed frequency track predicted probability?'),
      translate('Probabilidade média', 'Mean probability'), translate('Frequência observada', 'Observed frequency'),
      [{ name, points: curve }, { name: translate('Calibração ideal', 'Ideal calibration'), points: [[0, 0], [limit, limit]], reference: true }],
      { xMax: limit, yMax: limit, yPercent: true, inspect: true,
        note: translate('V4 · Mesmo holdout e escala para todos os métodos. Até dez grupos por quantis de score.', 'V4 · Same holdout and scale for all methods. Up to ten score quantile bins.') });
    figureHost.replaceChildren(chart, disclosure(translate('Ver valores por faixa', 'View values by bin'), table(name,
      [translate('Faixa', 'Bin'), translate('Probabilidade média', 'Mean probability'), translate('Frequência observada', 'Observed frequency')],
      curve.map(([predicted, observed], index) => [index + 1, percent(predicted), percent(observed)]))));
  };
  controls.select.addEventListener('change', render);
  host.append(controls.wrapper, stats, figureHost);
  render();
  const shap = document.querySelector('[data-result="shap"]');
  const feature = choice(translate('Variável', 'Feature'), run.shap.map(([name]) => [name, name]));
  const importance = node('div');
  const renderImportance = () => {
    const selected = run.shap.findIndex(([name]) => name === feature.select.value);
    const visible = run.shap.slice(0, 7);
    if (selected >= 7) visible.push(run.shap[selected]);
    const chart = barTable(translate('Importância global do LightGBM explicativo', 'Global importance of the explanatory LightGBM'), 'mean |SHAP|', visible);
    chart.querySelectorAll('tbody tr').forEach((row, i) => {
      if (visible[i][0] === feature.select.value) row.classList.add('credit-selected-feature');
    });
    importance.replaceChildren(chart);
  };
  feature.select.addEventListener('change', renderImportance);
  shap.append(feature.wrapper, importance);
  renderImportance();
  artifactCharts(shap, run.charts);
  if (!run.charts?.includes('shap_summary.png')) {
    shap.append(node('p', translate('O export contém médias agregadas. Beeswarm e waterfall exigem contribuições por observação.', 'The export contains aggregate means. Beeswarm and waterfall require per-observation contributions.'), { class: 'credit-source' }));
  }
  renderDecision(run);
  hidePending(['shap', 'calibration', 'decision']);
}

function renderMonitoring(run) {
  const host = document.querySelector('[data-result="monitoring"]');
  const segments = { 'até 30': translate('até 30', '30 or younger'), 'mais de 60': translate('mais de 60', 'over 60') };
  const technical = disclosure(translate('Ver métricas por faixa etária e intervalos bootstrap', 'View age-segment metrics and bootstrap intervals'),
    barTable(translate('PSI por variável', 'PSI by feature'), 'PSI', run.psi),
    table(`${translate('Segmentos', 'Segments')} · ${run.segmentFeature} · ${translate('limiar fixo', 'fixed threshold')} ${percent(run.threshold)}`,
      [translate('Grupo', 'Group'), 'n', translate('Prevalência', 'Prevalence'), 'ROC-AUC', 'AP', 'Brier', translate('Sinalizados', 'Flagged'), 'Recall', 'FPR'],
      run.segments.map(([name, n, prevalence, roc, ap, brier, flagged, recall, fpr]) =>
        [segments[name] ?? name, number.format(n), percent(prevalence), metric(roc), metric(ap), metric(brier), percent(flagged), percent(recall), percent(fpr)])),
    table(translate('Bootstrap percentil de 95% no holdout', '95% percentile bootstrap on the holdout'),
      [translate('Métrica', 'Metric'), '2.5%', translate('Mediana', 'Median'), '97.5%'],
      run.intervals.map(([name, ...values]) => [name, ...values.map(metric)])));
  host.append(technical);
  if (run.quality) {
    const { features, typeMismatches, missingAlerts, topMissingChanges } = run.quality;
    technical.append(node('p', translate(
      `Qualidade dos dados: ${number.format(features)} variáveis, ${number.format(typeMismatches)} divergências de tipo e ${number.format(missingAlerts)} alertas de variação de nulos de pelo menos 5 p.p.`,
      `Data quality: ${number.format(features)} features, ${number.format(typeMismatches)} type mismatches, and ${number.format(missingAlerts)} missingness alerts at a 5 pp threshold.`,
    )), table(translate('Maiores variações de nulos', 'Largest missingness changes'),
      [translate('Variável', 'Feature'), translate('Desenvolvimento', 'Development'), 'Holdout', 'Δ (pp)'],
      topMissingChanges.map(([name, dev, hold, delta]) => [name, percent(dev), percent(hold), metric(delta)])));
  }
  artifactCharts(technical, run.charts);
  hidePending(['monitoring']);
}

function decisionTables(summary, title) {
  const { tp, fp, tn, fn, precision, recall, fpr, flagRate, cost, totalCost } = summary;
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
        [translate('Custo total hipotético', 'Total hypothetical cost'), number.format(totalCost)],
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
  const dynamic = node('div', null, { class: 'credit-chart-pair' });
  const figures = node('div', null, { class: 'credit-lab-figures' });
  const costPlot = node('div', null, { class: 'credit-cost-plot' });
  const scores = run.decision.scoreBins ? thresholdHistogram(run.decision.scoreBins, threshold.input) : null;
  if (scores) figures.append(scores.chart);
  figures.append(costPlot);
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
    scores?.sync();
    dynamic.replaceChildren(...decisionTables(current, translate('Matriz no desenvolvimento', 'Development confusion matrix')));
    costPlot.replaceChildren(plot(
      translate('Figura 6. Como o custo varia com o limiar no desenvolvimento?', 'Figure 6. How does cost vary by threshold on development data?'),
      translate('Limiar', 'Threshold'), translate('Custo por solicitação', 'Cost per application'),
      [{ name: translate('Desenvolvimento', 'Development'), points }],
      { yMax: Math.max(...summaries.map(({ cost }) => cost), .001), marker: [current.threshold, current.cost],
        note: translate('Fonte: v4_threshold_development.csv. Custo hipotético em unidades por solicitação.', 'Source: v4_threshold_development.csv. Hypothetical cost in units per application.') },
    ));
  };
  controls.addEventListener('input', render);
  render();
  host.append(controls, figures, status, dynamic, disclosure(
    translate('Ver avaliação no holdout com limiar fixado', 'View holdout at the frozen threshold'),
    node('p', `${runLabel(run)} · ${translate('limiar congelado', 'frozen threshold')} ${percent(holdout[0])} · FP = 1 · FN = 10`),
    ...decisionTables(decisionSummary(holdout, 1, 10), translate('Matriz no holdout independente', 'Independent holdout confusion matrix')),
  ));
}

function hidePending(panels) {
  panels.forEach((panel) => { document.querySelector(`[data-empty="${panel}"]`).hidden = true; });
}

const unitValue = (value) => Number.isFinite(value) && value >= 0 && value <= 1;
const validCurve = (points) => Array.isArray(points) && points.length > 0
  && points.every((point) => Array.isArray(point) && point.length === 2 && point.every(unitValue));

async function loadResults() {
  if (resultsUrl.protocol === 'file:') return;
  const pending = Array.from(document.querySelectorAll('[data-empty]'), (element) => ({
    element, fallback: element.textContent,
  }));
  pending.forEach(({ element }) => {
    element.setAttribute('role', 'status');
    element.textContent = translate('Carregando resultados…', 'Loading results…');
  });
  let unavailable = false;
  try {
    const response = await fetch(resultsUrl);
    if (!response.ok) throw new Error('Results request failed');
    const data = await response.json();
    if (data?.schemaVersion !== 1) throw new Error('Unsupported results manifest');
    const panels = [
      ['v1', renderBaseline], ['v2', renderFeatures], ['v3', renderComparison],
      ['v4', renderCalibration], ['v4_1', renderIndependentV41], ['v5', renderMonitoring],
    ];
    for (const [key, render] of panels) {
      if (data[key]) {
        try { await render(data[key]); }
        catch (error) { console.warn('Invalid Home Credit results:', key, error); }
      }
    }
    if (data.v4?.decision?.scoreBins || data.v5?.bins) {
      await stabilityExplorer(data.v4?.decision?.scoreBins, data.v5);
    }
  } catch {
    unavailable = true;
  } finally {
    pending.forEach(({ element, fallback }) => {
      if (!element.hidden) element.textContent = unavailable
        ? translate('Não foi possível carregar os resultados. Recarregue a página para tentar novamente.',
          'Results could not be loaded. Reload the page to try again.')
        : fallback;
    });
  }
}

function setupContents() {
  const links = Array.from(document.querySelectorAll('.credit-toc a'));
  const sections = links.map((link) => document.querySelector(link.hash));
  let current = -1;
  let scheduled = false;
  const update = () => {
    scheduled = false;
    const line = Math.min(innerHeight * .35, 250);
    const next = sections.findLastIndex((section) => section.getBoundingClientRect().top <= line);
    if (next === current) return;
    links[current]?.removeAttribute('aria-current');
    links[next]?.setAttribute('aria-current', 'location');
    current = next;
  };
  const schedule = () => {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(update);
  };
  addEventListener('scroll', schedule, { passive: true });
  addEventListener('resize', schedule);
  update();
  return schedule;
}

creditControls.addEventListener('input', updateCreditChart);
updateCreditChart();
creditControls.hidden = false;
setupImbalance();
const refreshContents = setupContents();
loadResults().then(refreshContents);
