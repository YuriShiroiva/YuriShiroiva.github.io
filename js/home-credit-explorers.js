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

function stabilityExplorer(bins, monitoring) {
  const host = document.querySelector('[data-result="stability"]');
  const feature = choice(translate('Variável', 'Feature'), [
    ['score', translate('Score calibrado', 'Calibrated score')],
    ...(monitoring?.psi ?? []).map(([name]) => [name, name]),
  ]);
  const view = choice(translate('Visualização', 'View'), [
    ['distribution', translate('Distribuições', 'Distributions')],
    ['delta', translate('Diferença por faixa', 'Difference by bin')],
  ]);
  const data = [bins.development, bins.holdout].map((counts) => {
    const total = combineCounts(counts);
    const n = total.reduce((a, b) => a + b, 0);
    return scoreBars(bins.edges, total.map((value) => value / n), 5);
  });
  const plotHost = node('div');
  const psi = node('p', null, { class: 'credit-measure' });
  const title = translate('Figura 7. Como a distribuição do score muda entre as amostras?', 'Figure 7. How does the score distribution change between samples?');
  const axis = translate('Probabilidade calibrada', 'Calibrated probability');
  const reference = translate('Desenvolvimento OOF', 'Out-of-fold development');
  const evaluation = 'Holdout';
  const note = translate('Fontes: agregados do desenvolvimento e previsões do holdout da V4. Faixas de 5 p.p. O PSI reportado pela V5 usa cortes por quantis da referência.', 'Sources: V4 development aggregates and holdout predictions. Five-percentage-point bins. V5 PSI uses reference quantile cutoffs.');
  const maxShare = Math.max(...data.flat().map(([, , share]) => share), .01);
  const render = () => {
    const name = feature.select.value;
    const isScore = name === 'score';
    view.wrapper.hidden = !isScore;
    detailsDisclosure.hidden = !isScore;
    const value = isScore ? monitoring?.scorePsi : monitoring?.psi.find(([key]) => key === name)?.[1];
    psi.textContent = value == null ? '' : `PSI (V5) ${metric(value)}`;
    if (!isScore) {
      plotHost.replaceChildren(node('p', translate(
        'O CSV da V5 traz o PSI desta variável. As duas distribuições exigem contagens exportadas com os mesmos cortes para referência e avaliação.',
        'V5 exports PSI for this feature. The two distributions require counts exported with matching cutoffs for reference and evaluation.',
      ), { class: 'credit-source' }));
      return;
    }
    if (view.select.value === 'delta') {
      const bars = data[0].map(([a, b, share], index) => [a, b, data[1][index][2] - share]);
      const max = Math.max(...bars.map(([, , v]) => Math.abs(v)), .005);
      plotHost.replaceChildren(plot(title, axis, translate('Diferença (p.p.)', 'Difference (pp)'),
        [{ name: 'Holdout − OOF', bars: bars.map(([a, b, v]) => [a, b, 100 * v]) }], { yMax: 100 * max, yMin: -100 * max, note }));
      return;
    }
    plotHost.replaceChildren(plot(title, axis, translate('Proporção por faixa', 'Share per bin'), data.map((bars, i) => ({
      name: i === 0 ? reference : evaluation,
      points: bars.flatMap(([a, b, v]) => [[a, v], [b, v]]),
    })), { yMax: maxShare, yPercent: true, note }));
  };
  const details = table(translate('Proporções e diferenças por faixa', 'Bin shares and differences'),
    [translate('Faixa do score', 'Score bin'), reference, evaluation, 'Δ (pp)'],
    data[0].map(([a, b, share], i) => [`${percent(a)}–${percent(b)}`, percent(share), percent(data[1][i][2]), metric(100 * (data[1][i][2] - share))]));
  view.select.addEventListener('change', render);
  feature.select.addEventListener('change', render);
  const detailsDisclosure = disclosure(translate('Ver proporções por faixa', 'View bin shares'), details);
  const controls = node('div', null, { class: 'credit-choices' });
  controls.append(feature.wrapper, view.wrapper);
  host.append(controls, psi, plotHost, detailsDisclosure);
  render();
}
