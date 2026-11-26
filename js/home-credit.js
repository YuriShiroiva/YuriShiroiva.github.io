const creditChart = document.querySelector('[data-credit-simulator]');
const probabilityInput = creditChart.querySelector('#credit-probability');
const missedInput = creditChart.querySelector('#credit-missed');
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
  const flagLoss = 1 - probability;
  const passLoss = probability * missedCost;
  const maxLoss = Math.max(flagLoss, passLoss);

  creditChart.querySelector('[data-credit-probability-value]').textContent = thresholdFormat.format(probability);
  creditChart.querySelector('[data-credit-missed-value]').textContent = missedCost + '×';
  creditChart.querySelector('[data-credit-flag-value]').textContent = costFormat.format(flagLoss);
  creditChart.querySelector('[data-credit-pass-value]').textContent = costFormat.format(passLoss);
  creditChart.querySelector('[data-credit-threshold]').textContent = thresholdFormat.format(1 / (1 + missedCost));
  creditChart.querySelector('[data-credit-flag]').style.width = (100 * flagLoss / maxLoss) + '%';
  creditChart.querySelector('[data-credit-pass]').style.width = (100 * passLoss / maxLoss) + '%';
}

creditControls.addEventListener('input', updateCreditChart);
updateCreditChart();
creditControls.hidden = false;
