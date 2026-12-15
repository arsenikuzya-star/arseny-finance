(() => {
  const ids = ['loan-amount', 'loan-rate', 'loan-years', 'loan-extra'];
  const fields = Object.fromEntries(ids.map(id => [id, document.getElementById(id)]));
  const ranges = [...document.querySelectorAll('.loan-range')];
  const earlyToggle = document.getElementById('early-toggle');
  const earlyOptions = document.getElementById('early-options');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const money = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 0 });
  const precise = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 2 });
  const axisNumber = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 3 });
  const formatMoney = value => `${money.format(Math.max(0, Math.round(value)))} ₽`;
  const SVG_NS = 'http://www.w3.org/2000/svg';

  const svg = document.getElementById('loan-chart');
  const chartVisual = document.getElementById('chart-visual');
  const chartGrid = document.getElementById('chart-grid');
  const chartLabels = document.getElementById('chart-labels');
  const chartEndpoints = document.getElementById('chart-endpoints');
  const chartTooltip = document.getElementById('chart-tooltip');
  const chartGuide = document.getElementById('chart-guide');
  const guideLine = document.getElementById('chart-guide-line');
  const guideStandard = document.getElementById('chart-guide-standard');
  const guideEarly = document.getElementById('chart-guide-early');
  const lineStandard = document.getElementById('line-standard');
  const lineEarly = document.getElementById('line-early');
  const lineEarlyGlow = document.getElementById('line-early-glow');
  const areaStandard = document.getElementById('area-standard');
  const areaEarly = document.getElementById('area-early');

  let hasInteracted = false;
  let chartState = null;
  let resizeFrame = 0;

  const pluralYears = value => {
    const mod10 = value % 10;
    const mod100 = value % 100;
    if (mod10 === 1 && mod100 !== 11) return 'год';
    if (mod10 >= 2 && mod10 <= 4 && (mod100 < 12 || mod100 > 14)) return 'года';
    return 'лет';
  };

  function formatTerm(months) {
    const safe = Math.max(0, Math.round(months));
    const years = Math.floor(safe / 12);
    const rest = safe % 12;
    if (years === 0) return `${rest} мес.`;
    if (rest === 0) return `${years} ${pluralYears(years)}`;
    return `${years} ${pluralYears(years)} ${rest} мес.`;
  }

  function formatAxisTerm(months) {
    if (months === 0) return '0';
    if (months % 12 === 0) {
      const years = months / 12;
      return `${years} ${pluralYears(years)}`;
    }
    if (months < 12) return `${months} мес.`;
    return `${precise.format(Math.round((months / 12) * 100) / 100)} г.`;
  }

  function formatAxisMoney(value) {
    if (value <= 0) return '0';
    return axisNumber.format(value / 1000000);
  }

  function chooseStep(totalMonths) {
    const candidates = [120, 60, 36, 24, 12, 6];
    for (const step of candidates) {
      if (totalMonths % step !== 0) continue;
      const intervals = totalMonths / step;
      if (intervals >= 3 && intervals <= 5) return step;
    }
    return 0;
  }

  function svgEl(tag, attrs = {}, text) {
    const element = document.createElementNS(SVG_NS, tag);
    for (const [key, value] of Object.entries(attrs)) element.setAttribute(key, String(value));
    if (text !== undefined) element.textContent = text;
    return element;
  }

  function updateRangeVisuals() {
    ranges.forEach(range => {
      const min = Number(range.min);
      const max = Number(range.max);
      const value = Number(range.value);
      const progress = max > min ? ((value - min) / (max - min)) * 100 : 0;
      range.style.background = `linear-gradient(90deg, var(--accent) 0%, var(--accent) ${progress}%, #343434 ${progress}%, #343434 100%)`;
    });
  }

  function simulate(principal, annualRate, months, extra = 0) {
    const monthlyRate = annualRate / 1200;
    const scheduledPayment = monthlyRate === 0
      ? principal / months
      : principal * monthlyRate / (1 - Math.pow(1 + monthlyRate, -months));
    let balance = principal;
    let interestTotal = 0;
    const balances = [balance];
    let count = 0;
    while (balance > 0.005 && count < 600) {
      const interest = balance * monthlyRate;
      const payment = Math.min(balance + interest, scheduledPayment + extra);
      const principalPaid = payment - interest;
      if (principalPaid <= 0) return { error: 'Платёж не покрывает проценты. Увеличьте платёж или проверьте ставку.' };
      balance = Math.max(0, balance - principalPaid);
      interestTotal += interest;
      balances.push(balance);
      count += 1;
    }
    return { scheduledPayment, interestTotal, months: count, balances };
  }

  function animateNumber(element, target, suffix = ' ₽') {
    const current = Number(element.dataset.value || 0);
    element.dataset.value = String(target);
    if (reducedMotion.matches) {
      element.textContent = `${money.format(Math.round(target))}${suffix}`;
      return;
    }
    const start = performance.now();
    const duration = 280;
    const frame = now => {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      element.textContent = `${money.format(Math.round(current + (target - current) * eased))}${suffix}`;
      if (t < 1) requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }

  function buildLine(balances, months, xAt, yAt) {
    const parts = [];
    const limit = Math.min(months, balances.length - 1);
    for (let month = 0; month <= limit; month += 1) {
      parts.push(`${month ? 'L' : 'M'}${xAt(month).toFixed(1)},${yAt(balances[month]).toFixed(1)}`);
    }
    return parts.join(' ');
  }

  function renderChart() {
    if (!chartState) return;
    const state = chartState;
    const width = Math.max(250, Math.round(chartVisual.clientWidth || 540));
    const narrow = width < 420;
    const height = narrow ? 220 : 246;
    const padL = narrow ? 44 : 50;
    const padR = 10;
    const padT = 14;
    const padB = 24;
    const plotW = width - padL - padR;
    const plotH = height - padT - padB;
    const yBot = padT + plotH;
    const xAt = month => padL + plotW * Math.min(Math.max(month, 0), state.totalMonths) / state.totalMonths;
    const yAt = balance => padT + plotH * (1 - Math.min(Math.max(balance, 0), state.principal) / state.principal);

    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    state.geo = { width, height, padL, padT, padB, plotW, plotH, yBot, xAt, yAt };

    // Сетка и подписи осей
    chartGrid.replaceChildren();
    chartLabels.replaceChildren();
    chartEndpoints.replaceChildren();

    [0, 0.25, 0.5, 0.75, 1].forEach(fraction => {
      const y = padT + plotH * (1 - fraction);
      const modifier = fraction === 0 ? ' chart-grid-line--base' : fraction === 0.5 ? ' chart-grid-line--mid' : '';
      chartGrid.appendChild(svgEl('line', {
        x1: padL, y1: y.toFixed(1), x2: width - padR, y2: y.toFixed(1),
        class: `chart-grid-line${modifier}`,
      }));
    });

    const step = chooseStep(state.totalMonths);
    const tickMonths = [];
    if (step) {
      for (let month = 0; month <= state.totalMonths; month += step) tickMonths.push(month);
    } else {
      for (let i = 0; i <= 4; i += 1) tickMonths.push(Math.round(state.totalMonths * i / 4));
    }
    tickMonths.forEach((month, index) => {
      const x = xAt(month);
      if (index > 0 && index < tickMonths.length - 1) {
        chartGrid.appendChild(svgEl('line', {
          x1: x.toFixed(1), y1: padT, x2: x.toFixed(1), y2: yBot,
          class: 'chart-grid-line chart-grid-line--v',
        }));
      }
      const anchor = index === 0 ? 'start' : index === tickMonths.length - 1 ? 'end' : 'middle';
      chartLabels.appendChild(svgEl('text', {
        x: x.toFixed(1), y: height - 7, 'text-anchor': anchor, class: 'chart-tick',
      }, formatAxisTerm(month)));
    });

    [0, 0.5, 1].forEach(fraction => {
      const y = padT + plotH * (1 - fraction);
      chartLabels.appendChild(svgEl('text', {
        x: padL - 8, y: y.toFixed(1), dy: '0.34em', 'text-anchor': 'end',
        class: fraction === 0 ? 'chart-tick chart-tick--num chart-tick--strong' : 'chart-tick chart-tick--num',
      }, formatAxisMoney(state.principal * fraction)));
    });

    // Кривые
    const standardPath = buildLine(state.standard.balances, state.standard.months, xAt, yAt);
    const standardEndX = xAt(state.standard.months);
    lineStandard.setAttribute('d', standardPath);
    areaStandard.setAttribute('d', `${standardPath} L${standardEndX.toFixed(1)},${yBot.toFixed(1)} L${padL},${yBot.toFixed(1)} Z`);

    if (state.showEarly) {
      const earlyPath = buildLine(state.accelerated.balances, state.accelerated.months, xAt, yAt);
      const earlyEndX = xAt(state.accelerated.months);
      lineEarly.setAttribute('d', earlyPath);
      lineEarlyGlow.setAttribute('d', earlyPath);
      areaEarly.setAttribute('d', `${earlyPath} L${earlyEndX.toFixed(1)},${yBot.toFixed(1)} L${padL},${yBot.toFixed(1)} Z`);

      chartEndpoints.appendChild(svgEl('circle', {
        cx: standardEndX.toFixed(1), cy: yBot.toFixed(1), r: 3,
        fill: '#8c8c87', stroke: '#0f0f0f', 'stroke-width': 1.5,
      }));
      chartEndpoints.appendChild(svgEl('circle', {
        cx: earlyEndX.toFixed(1), cy: yBot.toFixed(1), r: 8.5, fill: 'none',
        stroke: '#2589FF', 'stroke-opacity': 0.32, 'stroke-width': 1.3,
      }));
      chartEndpoints.appendChild(svgEl('circle', {
        cx: earlyEndX.toFixed(1), cy: yBot.toFixed(1), r: 3.7,
        fill: '#2589FF', stroke: '#0f0f0f', 'stroke-width': 2,
      }));

      if (state.accelerated.months < state.standard.months && earlyEndX < width - 104) {
        const labelX = earlyEndX + 12;
        chartLabels.appendChild(svgEl('text', {
          x: labelX.toFixed(1), y: (yBot - 25).toFixed(1), class: 'chart-end-caption',
        }, 'ДОЛГ ЗАКРЫТ'));
        chartLabels.appendChild(svgEl('text', {
          x: labelX.toFixed(1), y: (yBot - 10).toFixed(1), class: 'chart-end-label',
        }, formatTerm(state.accelerated.months)));
      }
    } else {
      lineEarly.setAttribute('d', '');
      lineEarlyGlow.setAttribute('d', '');
      areaEarly.setAttribute('d', '');
    }
  }

  function hideGuide() {
    chartGuide.classList.remove('is-visible');
    chartTooltip.classList.remove('is-visible');
    chartTooltip.setAttribute('aria-hidden', 'true');
  }

  function updateGuide(clientX, clientY) {
    if (!chartState || !chartState.geo) return;
    const state = chartState;
    const geo = state.geo;
    const rect = svg.getBoundingClientRect();
    const px = clientX - rect.left;
    const py = clientY - rect.top;
    const ratio = Math.min(1, Math.max(0, (px - geo.padL) / geo.plotW));
    const month = Math.round(ratio * state.totalMonths);
    const x = geo.xAt(month);
    const standardBalance = state.standard.balances[Math.min(month, state.standard.months)] ?? 0;
    const earlyBalance = state.showEarly
      ? (state.accelerated.balances[Math.min(month, state.accelerated.months)] ?? 0)
      : 0;

    guideLine.setAttribute('x1', x.toFixed(1));
    guideLine.setAttribute('x2', x.toFixed(1));
    guideLine.setAttribute('y1', geo.padT);
    guideLine.setAttribute('y2', geo.yBot);
    guideStandard.setAttribute('cx', x.toFixed(1));
    guideStandard.setAttribute('cy', geo.yAt(standardBalance).toFixed(1));
    if (state.showEarly) {
      guideEarly.setAttribute('cx', x.toFixed(1));
      guideEarly.setAttribute('cy', geo.yAt(earlyBalance).toFixed(1));
      guideEarly.style.display = '';
    } else {
      guideEarly.style.display = 'none';
    }
    chartGuide.classList.add('is-visible');

    const title = month === 0 ? 'Сейчас' : `Через ${formatTerm(month)}`;
    const rows = [
      `<div class="chart-tooltip-row chart-tooltip-row--standard"><i></i><span>${state.showEarly ? 'Без досрочных' : 'Обычный график'}</span><b>${formatMoney(standardBalance)}</b></div>`,
    ];
    if (state.showEarly) {
      rows.push(`<div class="chart-tooltip-row chart-tooltip-row--early"><i></i><span>С досрочными</span><b>${formatMoney(earlyBalance)}</b></div>`);
    }
    chartTooltip.innerHTML = `<p class="chart-tooltip-title">${title}</p>${rows.join('')}`;
    chartTooltip.classList.add('is-visible');
    chartTooltip.setAttribute('aria-hidden', 'false');

    const tooltipWidth = chartTooltip.offsetWidth;
    const tooltipHeight = chartTooltip.offsetHeight;
    let left = px + 16;
    if (left + tooltipWidth > geo.width - 4) left = px - tooltipWidth - 16;
    left = Math.max(4, Math.min(geo.width - tooltipWidth - 4, left));
    let top = py - tooltipHeight - 14;
    if (top < 4) top = py + 18;
    top = Math.max(4, Math.min(geo.height - tooltipHeight - 4, top));
    chartTooltip.style.left = `${Math.round(left)}px`;
    chartTooltip.style.top = `${Math.round(top)}px`;
  }

  function update() {
    const principal = Math.max(10000, Number(fields['loan-amount'].value) || 0);
    const annualRate = Math.max(0, Number(fields['loan-rate'].value) || 0);
    const years = Math.min(30, Math.max(1, Number(fields['loan-years'].value) || 1));
    const extra = earlyToggle.checked ? Math.max(0, Number(fields['loan-extra'].value) || 0) : 0;
    const months = years * 12;
    const standard = simulate(principal, annualRate, months);
    const accelerated = simulate(principal, annualRate, months, extra);

    if (standard.error || accelerated.error) {
      document.getElementById('time-saving').textContent = standard.error || accelerated.error;
      return;
    }

    animateNumber(document.getElementById('monthly-payment'), standard.scheduledPayment);
    animateNumber(document.getElementById('interest-standard'), standard.interestTotal);
    animateNumber(document.getElementById('interest-early'), accelerated.interestTotal);
    animateNumber(document.getElementById('interest-saving'), Math.max(0, standard.interestTotal - accelerated.interestTotal));

    const monthsSaved = Math.max(0, standard.months - accelerated.months);
    document.getElementById('time-saving').textContent = monthsSaved === 0
      ? 'Добавьте досрочный платёж, чтобы сократить срок.'
      : `Кредит закроется на ${formatTerm(monthsSaved)} раньше.`;
    document.getElementById('term-early').textContent = formatTerm(accelerated.months);
    document.getElementById('saving-highlight').classList.toggle('has-saving', earlyToggle.checked && monthsSaved > 0);
    document.getElementById('saving-label').textContent = earlyToggle.checked ? 'Процентов можно не платить' : 'Экономия на процентах';

    const showEarly = earlyToggle.checked && extra > 0;
    document.getElementById('comparison-chart').classList.toggle('no-early', !showEarly);
    document.getElementById('legend-standard-text').textContent = showEarly
      ? `Без досрочных · ${formatTerm(standard.months)}`
      : `Обычный график · ${formatTerm(standard.months)}`;
    document.getElementById('legend-early-text').textContent = `С досрочными · ${formatTerm(accelerated.months)}`;
    const sentence = text => (/[.!?]$/.test(text) ? text : `${text}.`);
    document.getElementById('chart-description').textContent = showEarly
      ? `Остаток основного долга по месяцам. Без досрочных платежей — ${sentence(formatTerm(standard.months))} С досрочными взносами — ${sentence(formatTerm(accelerated.months))}`
      : `Остаток основного долга по месяцам при обычном графике: ${sentence(formatTerm(standard.months))}`;

    chartState = {
      principal,
      totalMonths: Math.max(months, standard.months, accelerated.months),
      standard,
      accelerated,
      showEarly,
      geo: null,
    };
    hideGuide();
    renderChart();
    updateRangeVisuals();
    if (hasInteracted && typeof ym === 'function') ym(114938252, 'reachGoal', 'tool_calculate', { tool: 'credit_calculator' });
  }

  ranges.forEach(range => {
    const field = fields[range.dataset.for];
    range.addEventListener('input', () => {
      if (range.disabled) return;
      hasInteracted = true;
      field.value = range.value;
      update();
    });
    field.addEventListener('input', () => {
      if (field.disabled) return;
      hasInteracted = true;
      const min = Number(field.min);
      const max = Number(field.max);
      const value = Number(field.value);
      if (Number.isFinite(value) && value >= min && value <= max) range.value = String(value);
      update();
    });
    field.addEventListener('change', () => {
      if (field.disabled) return;
      const min = Number(field.min);
      const max = Number(field.max);
      field.value = String(Math.min(max, Math.max(min, Number(field.value) || min)));
      range.value = field.value;
      update();
    });
  });

  earlyToggle.addEventListener('change', () => {
    const enabled = earlyToggle.checked;
    fields['loan-extra'].disabled = !enabled;
    ranges.find(range => range.dataset.for === 'loan-extra').disabled = !enabled;
    earlyOptions.setAttribute('aria-hidden', String(!enabled));
    earlyOptions.classList.toggle('is-open', enabled);
    hasInteracted = true;
    update();
  });

  document.getElementById('loan-reset').addEventListener('click', () => {
    fields['loan-amount'].value = '5000000';
    fields['loan-rate'].value = '18';
    fields['loan-years'].value = '20';
    fields['loan-extra'].value = '20000';
    earlyToggle.checked = false;
    fields['loan-extra'].disabled = true;
    ranges.find(range => range.dataset.for === 'loan-extra').disabled = true;
    earlyOptions.setAttribute('aria-hidden', 'true');
    earlyOptions.classList.remove('is-open');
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
  if ('ResizeObserver' in window) {
    new ResizeObserver(scheduleResize).observe(chartVisual);
  } else {
    window.addEventListener('resize', scheduleResize);
  }

  update();
  if (typeof ym === 'function') ym(114938252, 'reachGoal', 'tool_open', { tool: 'credit_calculator' });
})();
