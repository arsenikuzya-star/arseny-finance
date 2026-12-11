(() => {
  const ids = ['loan-amount', 'loan-rate', 'loan-years', 'loan-extra'];
  const fields = Object.fromEntries(ids.map(id => [id, document.getElementById(id)]));
  const ranges = [...document.querySelectorAll('.loan-range')];
  const earlyToggle = document.getElementById('early-toggle');
  const earlyOptions = document.getElementById('early-options');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const money = new Intl.NumberFormat('ru-RU', { maximumFractionDigits: 0 });
  const formatMoney = value => `${money.format(Math.max(0, Math.round(value)))} ₽`;
  let hasInteracted = false;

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

  function linePath(values, totalMonths) {
    const width = 600;
    const height = 200;
    const sampled = [];
    const sampleCount = 36;
    for (let i = 0; i <= sampleCount; i += 1) {
      const month = Math.round(totalMonths * i / sampleCount);
      const value = values[Math.min(month, values.length - 1)] ?? 0;
      sampled.push([width * i / sampleCount, height - height * value]);
    }
    return sampled.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ');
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
    const yearsSaved = Math.floor(monthsSaved / 12);
    const monthsRemaining = monthsSaved % 12;
    const savedText = monthsSaved === 0
      ? 'Добавьте досрочный платёж, чтобы сократить срок.'
      : `Кредит закроется на ${yearsSaved ? `${yearsSaved} ${yearsSaved === 1 ? 'год' : yearsSaved < 5 ? 'года' : 'лет'}` : ''}${yearsSaved && monthsRemaining ? ' и ' : ''}${monthsRemaining ? `${monthsRemaining} мес.` : ''} раньше.`;
    document.getElementById('time-saving').textContent = savedText;
    document.getElementById('term-early').textContent = `${Math.floor(accelerated.months / 12)} лет ${accelerated.months % 12} мес.`;
    document.getElementById('chart-mid').textContent = `${Math.round(standard.months / 2)} мес.`;
    document.getElementById('chart-end').textContent = `${standard.months} мес.`;

    const standardValues = standard.balances.map(value => value / principal);
    const earlyValues = accelerated.balances.map(value => value / principal);
    const standardPath = linePath(standardValues, months);
    const earlyPath = linePath(earlyValues, months);
    const earlyArea = `${earlyPath} L600,200 L0,200 Z`;
    document.getElementById('line-standard').setAttribute('d', standardPath);
    document.getElementById('area-standard').setAttribute('d', `${standardPath} L600,200 L0,200 Z`);
    document.getElementById('line-early').setAttribute('d', earlyPath);
    document.getElementById('area-early').setAttribute('d', earlyArea);
    const dotMonth = Math.min(accelerated.months, Math.round(accelerated.months / 2));
    const dotBalance = earlyValues[dotMonth] ?? 0;
    document.getElementById('chart-dot').setAttribute('cx', String(600 * dotMonth / months));
    document.getElementById('chart-dot').setAttribute('cy', String(200 - 200 * dotBalance));
    document.getElementById('saving-highlight').classList.toggle('has-saving', earlyToggle.checked && monthsSaved > 0);
    document.getElementById('saving-label').textContent = earlyToggle.checked ? 'Процентов можно не платить' : 'Экономия на процентах';
    document.getElementById('comparison-chart').classList.toggle('no-early', !earlyToggle.checked);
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

  update();
  if (typeof ym === 'function') ym(114938252, 'reachGoal', 'tool_open', { tool: 'credit_calculator' });
})();
