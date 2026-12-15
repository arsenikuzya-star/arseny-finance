(() => {
  const fieldIds = ['sim-expenses', 'sim-savings', 'sim-monthly', 'sim-cut', 'sim-side'];
  const fields = Object.fromEntries(fieldIds.map(id => [id, document.getElementById(id)]));
  const ranges = [...document.querySelectorAll('.loan-range[data-for]')];
  const lossRange = document.getElementById('sim-loss');
  const lossValue = document.getElementById('sim-loss-value');
  const money = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 0 });
  const compact1 = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 1 });
  const formatMoney = value => `${money.format(Math.max(0, Math.round(value)))} ₽`;
  const formatSigned = value => value < 0 ? `−${money.format(Math.round(-value))} ₽` : `${money.format(Math.round(value))} ₽`;
  const formatMonths = value => compact1.format(Math.round(value * 10) / 10);
  const monthWord = value => {
    const abs = Math.abs(value) % 100;
    const last = abs % 10;
    if (abs > 10 && abs < 20) return 'месяцев';
    if (last === 1) return 'месяц';
    if (last >= 2 && last <= 4) return 'месяца';
    return 'месяцев';
  };
  const monthLabel = value => `${value} ${monthWord(value)}`;
  const monthWordAfter = value => {
    const abs = Math.abs(value) % 100;
    const last = abs % 10;
    if (abs > 10 && abs < 20) return 'месяцев';
    if (last === 1) return 'месяца';
    return 'месяцев';
  };

  const svg = document.getElementById('sim-chart');
  const chartVisual = document.getElementById('sim-chart-visual');
  const chartGrid = document.getElementById('sim-chart-grid');
  const chartLabels = document.getElementById('sim-chart-labels');
  const lossBand = document.getElementById('sim-loss-band');
  const clipPos = document.getElementById('sim-clip-pos-rect');
  const clipNeg = document.getElementById('sim-clip-neg-rect');
  const areaPath = document.getElementById('sim-area');
  const areaPathNeg = document.getElementById('sim-area-neg');
  const linePath = document.getElementById('sim-path');
  const linePathNeg = document.getElementById('sim-path-neg');
  const chartGuide = document.getElementById('sim-chart-guide');
  const guideLine = document.getElementById('sim-guide-line');
  const guideDot = document.getElementById('sim-guide-dot');
  const tooltip = document.getElementById('sim-tooltip');
  const runwayEl = document.getElementById('sim-runway');
  const verdictEl = document.getElementById('sim-verdict');
  const needEl = document.getElementById('sim-need');
  const leftEl = document.getElementById('sim-left');
  const baselineEl = document.getElementById('sim-baseline');

  const SVG_NS = 'http://www.w3.org/2000/svg';
  const HORIZON = 24;
  let chartState = null;
  let hasInteracted = false;
  let resizeFrame = 0;

  function svgEl(tag, attrs = {}, text) {
    const element = document.createElementNS(SVG_NS, tag);
    for (const [key, value] of Object.entries(attrs)) element.setAttribute(key, String(value));
    if (text !== undefined) element.textContent = text;
    return element;
  }

  function formatCompactAxis(value) {
    const abs = Math.abs(value);
    let text;
    if (abs >= 1000000) text = `${compact1.format(abs / 1000000)} млн`;
    else if (abs >= 10000) text = `${compact1.format(Math.round(abs / 1000))} тыс.`;
    else text = money.format(Math.round(abs));
    return `${value < 0 ? '−' : ''}${text}`;
  }

  function niceStep(range, targetTicks = 4) {
    if (range <= 0) return 1;
    const raw = range / targetTicks;
    const magnitude = Math.pow(10, Math.floor(Math.log10(raw)));
    const normalized = raw / magnitude;
    let step;
    if (normalized <= 1) step = 1;
    else if (normalized <= 2) step = 2;
    else if (normalized <= 2.5) step = 2.5;
    else if (normalized <= 5) step = 5;
    else step = 10;
    return step * magnitude;
  }

  function updateRangeVisuals() {
    [...ranges, lossRange].forEach(range => {
      if (!range) return;
      const min = Number(range.min);
      const max = Number(range.max);
      const value = Number(range.value);
      const progress = max > min ? ((value - min) / (max - min)) * 100 : 0;
      range.style.background = `linear-gradient(90deg, var(--accent) 0%, var(--accent) ${progress}%, #343434 ${progress}%, #343434 100%)`;
    });
  }

  function buildPath(balances, xAt, yAt) {
    return balances.map((balance, month) => `${month ? 'L' : 'M'}${xAt(month).toFixed(1)},${yAt(balance).toFixed(1)}`).join(' ');
  }

  function renderChart() {
    if (!chartState) return;
    const state = chartState;
    const width = Math.max(250, Math.round(chartVisual.clientWidth || 560));
    const narrow = width < 420;
    const height = narrow ? 230 : 250;
    const padL = narrow ? 58 : 64;
    const padR = 10;
    const padT = 14;
    const padB = 24;
    const plotW = width - padL - padR;
    const plotH = height - padT - padB;
    const yBot = padT + plotH;
    const highest = Math.max(state.savings, ...state.balances, 1);
    const lowest = Math.min(0, ...state.balances);
    const step = niceStep(highest - lowest, narrow ? 4 : 5);
    let yMin = Math.floor(lowest / step) * step;
    let yMax = Math.ceil(highest / step) * step;
    if (yMax <= 0) yMax = step;
    if (yMin > 0) yMin = 0;
    const yAt = value => padT + plotH * (1 - (value - yMin) / (yMax - yMin));
    const xAt = month => padL + plotW * month / HORIZON;
    const zeroY = yAt(0);

    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    state.geo = { width, height, padL, padT, plotW, plotH, yBot, zeroY, xAt, yAt };

    clipPos.setAttribute('x', 0);
    clipPos.setAttribute('y', 0);
    clipPos.setAttribute('width', width);
    clipPos.setAttribute('height', Math.max(0, zeroY));
    clipNeg.setAttribute('x', 0);
    clipNeg.setAttribute('y', Math.max(0, zeroY));
    clipNeg.setAttribute('width', width);
    clipNeg.setAttribute('height', Math.max(0, height - zeroY));

    lossBand.setAttribute('x', xAt(0).toFixed(1));
    lossBand.setAttribute('y', padT);
    lossBand.setAttribute('width', (xAt(state.loss) - xAt(0)).toFixed(1));
    lossBand.setAttribute('height', plotH);
    lossBand.setAttribute('fill', 'rgba(255,111,97,.065)');

    chartGrid.replaceChildren();
    chartLabels.replaceChildren();

    for (let value = yMin; value <= yMax + step / 2; value += step) {
      const y = yAt(value);
      chartGrid.appendChild(svgEl('line', {
        x1: padL, y1: y.toFixed(1), x2: width - padR, y2: y.toFixed(1),
        class: Math.abs(value) < 0.001 ? 'chart-grid-line chart-grid-line--base' : 'chart-grid-line',
      }));
      chartLabels.appendChild(svgEl('text', {
        x: padL - 7, y: y.toFixed(1), dy: '0.34em', 'text-anchor': 'end',
        class: Math.abs(value) < 0.001 ? 'chart-tick chart-tick--num chart-tick--strong' : 'chart-tick chart-tick--num',
      }, formatCompactAxis(value)));
    }

    const ticks = narrow ? [0, 12, 24] : [0, 6, 12, 18, 24];
    ticks.forEach((month, index) => {
      const x = xAt(month);
      if (index > 0 && index < ticks.length - 1) {
        chartGrid.appendChild(svgEl('line', {
          x1: x.toFixed(1), y1: padT, x2: x.toFixed(1), y2: yBot,
          class: 'chart-grid-line chart-grid-line--v',
        }));
      }
      const anchor = index === 0 ? 'start' : index === ticks.length - 1 ? 'end' : 'middle';
      chartLabels.appendChild(svgEl('text', {
        x: x.toFixed(1), y: height - 7, 'text-anchor': anchor, class: 'chart-tick',
      }, month === 0 ? '0' : `${month} мес.`));
    });

    const path = buildPath(state.balances, xAt, yAt);
    const fullArea = `${path} L${xAt(HORIZON).toFixed(1)},${zeroY.toFixed(1)} L${xAt(0).toFixed(1)},${zeroY.toFixed(1)} Z`;
    linePath.setAttribute('d', path);
    linePathNeg.setAttribute('d', path);
    areaPath.setAttribute('d', fullArea);
    areaPathNeg.setAttribute('d', fullArea);
  }

  function hideGuide() {
    chartGuide.classList.remove('is-visible');
    tooltip.classList.remove('is-visible');
    tooltip.setAttribute('aria-hidden', 'true');
  }

  function updateGuide(clientX, clientY) {
    if (!chartState || !chartState.geo) return;
    const state = chartState;
    const geo = state.geo;
    const rect = svg.getBoundingClientRect();
    const px = clientX - rect.left;
    const py = clientY - rect.top;
    const ratio = Math.min(1, Math.max(0, (px - geo.padL) / geo.plotW));
    const month = Math.round(ratio * HORIZON);
    const value = state.balances[month];
    const x = geo.xAt(month);
    guideLine.setAttribute('x1', x.toFixed(1));
    guideLine.setAttribute('x2', x.toFixed(1));
    guideLine.setAttribute('y1', geo.padT);
    guideLine.setAttribute('y2', geo.yBot);
    guideDot.setAttribute('cx', x.toFixed(1));
    guideDot.setAttribute('cy', geo.yAt(value).toFixed(1));
    guideDot.setAttribute('fill', value < 0 ? '#FF6F61' : '#2589FF');
    chartGuide.classList.add('is-visible');

    const title = month === 0 ? 'Старт' : `Через ${month} ${monthWord(month)}${month <= state.loss ? ' · без дохода' : ''}`;
    const rowClass = value < 0 ? 'chart-tooltip-row--negative' : 'chart-tooltip-row--early';
    tooltip.innerHTML = `<p class="chart-tooltip-title">${title}</p><div class="chart-tooltip-row ${rowClass}"><i></i><span>Остаток подушки</span><b>${formatSigned(value)}</b></div>`;
    tooltip.classList.add('is-visible');
    tooltip.setAttribute('aria-hidden', 'false');

    const tooltipWidth = tooltip.offsetWidth;
    const tooltipHeight = tooltip.offsetHeight;
    let left = px + 16;
    if (left + tooltipWidth > geo.width - 4) left = px - tooltipWidth - 16;
    left = Math.max(4, Math.min(geo.width - tooltipWidth - 4, left));
    let top = py - tooltipHeight - 14;
    if (top < 4) top = py + 18;
    top = Math.max(4, Math.min(geo.height - tooltipHeight - 4, top));
    tooltip.style.left = `${Math.round(left)}px`;
    tooltip.style.top = `${Math.round(top)}px`;
  }

  function update() {
    const expenses = Math.max(10000, Number(fields['sim-expenses'].value) || 0);
    const savings = Math.max(0, Number(fields['sim-savings'].value) || 0);
    const monthly = Math.max(0, Number(fields['sim-monthly'].value) || 0);
    const loss = Math.min(12, Math.max(1, Number(lossRange.value) || 1));
    const cut = Math.min(80, Math.max(0, Number(fields['sim-cut'].value) || 0));
    const side = Math.max(0, Number(fields['sim-side'].value) || 0);

    lossValue.textContent = monthLabel(loss);

    const reducedExpenses = expenses * (1 - cut / 100);
    const burn = reducedExpenses - side;
    const baselineRunway = Math.min(loss, savings / expenses);
    const balances = [savings];
    for (let month = 1; month <= HORIZON; month += 1) {
      balances.push(month <= loss ? balances[month - 1] - burn : balances[month - 1] + monthly);
    }
    const need = Math.max(0, burn * loss);
    const coversWhole = burn <= 0 || savings >= need;
    const runway = burn > 0 ? Math.min(loss, savings / burn) : loss;
    const remaining = balances[loss];

    runwayEl.textContent = coversWhole ? `${loss} мес.` : `${formatMonths(runway)} мес.`;
    if (burn <= 0) {
      verdictEl.textContent = `Подработка покрывает расходы — подушка не тает${remaining > savings ? `, а вырастает до ${formatMoney(remaining)}` : ''}.`;
    } else if (coversWhole) {
      verdictEl.textContent = `Хватит на весь простой. После ${loss} ${monthWordAfter(loss)} без дохода останется ${formatMoney(Math.max(0, remaining))}.`;
    } else {
      verdictEl.textContent = `Из ${monthLabel(loss)} без дохода. Не хватит ${formatMoney(Math.max(0, need - savings))} — нужно накопить больше или сократить расходы.`;
    }
    needEl.textContent = burn > 0 ? formatMoney(need) : '0 ₽';
    leftEl.textContent = remaining < 0 ? formatSigned(remaining) : formatMoney(remaining);
    baselineEl.textContent = `${formatMonths(baselineRunway)} мес.`;

    [3, 6, 12].forEach(months => {
      const target = expenses * months;
      const progress = target > 0 ? Math.min(100, savings / target * 100) : 100;
      document.getElementById(`sim-target-${months}-sum`).textContent = formatMoney(target);
      document.getElementById(`sim-target-${months}-bar`).style.width = `${progress.toFixed(1)}%`;
      document.getElementById(`sim-target-${months}-note`).textContent = savings >= target
        ? 'Цель собрана'
        : `Готово ${Math.round(progress)}% · не хватает ${formatMoney(target - savings)}`;
    });

    chartState = { expenses, savings, monthly, loss, cut, side, burn, balances };
    hideGuide();
    renderChart();
    updateRangeVisuals();
    if (hasInteracted && typeof ym === 'function') ym(114938252, 'reachGoal', 'tool_calculate', { tool: 'emergency_fund_simulator' });
  }

  ranges.forEach(range => {
    const field = fields[range.dataset.for];
    range.addEventListener('input', () => {
      hasInteracted = true;
      field.value = range.value;
      update();
    });
    field.addEventListener('input', () => {
      hasInteracted = true;
      const min = Number(field.min);
      const max = Number(field.max);
      const value = Number(field.value);
      if (Number.isFinite(value) && value >= min && value <= max) range.value = String(value);
      update();
    });
    field.addEventListener('change', () => {
      const min = Number(field.min);
      const max = Number(field.max);
      field.value = String(Math.min(max, Math.max(min, Number(field.value) || min)));
      range.value = field.value;
      update();
    });
  });

  lossRange.addEventListener('input', () => {
    hasInteracted = true;
    update();
  });

  document.getElementById('sim-reset').addEventListener('click', () => {
    fields['sim-expenses'].value = '90000';
    fields['sim-savings'].value = '300000';
    fields['sim-monthly'].value = '15000';
    fields['sim-cut'].value = '0';
    fields['sim-side'].value = '0';
    lossRange.value = '6';
    ranges.forEach(range => { range.value = fields[range.dataset.for].value; });
    update();
  });

  svg.addEventListener('pointermove', event => updateGuide(event.clientX, event.clientY));
  svg.addEventListener('pointerdown', event => updateGuide(event.clientX, event.clientY));
  svg.addEventListener('pointerleave', hideGuide);
  svg.addEventListener('pointercancel', hideGuide);
  svg.addEventListener('pointerup', event => {
    if (event.pointerType !== 'mouse') hideGuide();
  });

  const scheduleResize = () => {
    if (resizeFrame) return;
    resizeFrame = requestAnimationFrame(() => {
      resizeFrame = 0;
      if (!chartState) return;
      hideGuide();
      renderChart();
    });
  };
  if ('ResizeObserver' in window) new ResizeObserver(scheduleResize).observe(chartVisual);
  else window.addEventListener('resize', scheduleResize);

  update();
  if (typeof ym === 'function') ym(114938252, 'reachGoal', 'tool_open', { tool: 'emergency_fund_simulator' });
})();
