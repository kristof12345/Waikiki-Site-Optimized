/* Statistics Page Infographics */
(function () {
    'use strict';

    const isHu = document.documentElement.lang === 'hu';
    const root = document.documentElement;
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const charts = [];
    const COLORS = { teal: '#2a8c83', cyan: '#20a4c8', gold: '#c28a29', blue: '#1a528f', green: '#4e8b5a', sky: '#6ba4d9' };

    const isDark = () => root.classList.contains('body-dark');
    const ink = () => (isDark() ? '#c2cdd8' : '#4a5663');
    const grid = () => (isDark() ? 'rgba(255,255,255,0.08)' : 'rgba(22,34,47,0.08)');
    const fmt = (n, d) => n.toLocaleString(isHu ? 'hu-HU' : 'en-US', { maximumFractionDigits: d === undefined ? 1 : d });

    function once(el, fn, threshold) {
        if (!el) return;
        if (!('IntersectionObserver' in window)) { fn(el); return; }
        const io = new IntersectionObserver((entries) => {
            entries.forEach((e) => {
                if (e.isIntersecting) { fn(e.target); io.unobserve(e.target); }
            });
        }, { threshold: threshold || 0.25 });
        io.observe(el);
    }

    function themeChart(chart) {
        const o = chart.options;
        Object.values(o.scales || {}).forEach((s) => {
            s.ticks = Object.assign(s.ticks || {}, { color: ink() });
            s.grid = Object.assign(s.grid || {}, { color: grid() });
            if (s.title) s.title.color = ink();
        });
        if (o.plugins && o.plugins.legend) o.plugins.legend.labels = Object.assign(o.plugins.legend.labels || {}, { color: ink(), usePointStyle: true });
    }

    function makeChart(id, config) {
        const canvas = document.getElementById(id);
        if (!canvas || typeof Chart === 'undefined') return;
        config.options = Object.assign({ responsive: true, maintainAspectRatio: false, transitions: { active: { animation: { duration: 200 } } } }, config.options);
        config.options.plugins = Object.assign({ legend: { display: false } }, config.options.plugins);
        config.options.plugins.tooltip = Object.assign({ backgroundColor: 'rgba(0,34,68,0.95)', padding: 12, cornerRadius: 8 }, config.options.plugins.tooltip);
        config.plugins = (config.plugins || []).concat(revealPlugin);
        if (reduced) config.options.animation = false;
        once(canvas, () => {
            themeChart({ options: config.options });
            const chart = new Chart(canvas, config);
            charts.push(chart);
        }, 0.2);
    }

    function gradient(ctx, area, from, to) {
        const g = ctx.createLinearGradient(0, area.top, 0, area.bottom);
        g.addColorStop(0, from);
        g.addColorStop(1, to);
        return g;
    }

    // Smooth left-to-right reveal of line charts
    const revealPlugin = {
        id: 'reveal',
        beforeInit(chart) {
            const anim = chart.config.options.animation;
            if (anim && anim.onProgress && !reduced) chart.$reveal = 0;
        },
        beforeDatasetsDraw(chart) {
            const p = chart.$reveal === undefined ? 1 : chart.$reveal;
            if (p >= 1) return;
            const a = chart.chartArea;
            chart.ctx.save();
            chart.ctx.beginPath();
            chart.ctx.rect(a.left - 10, a.top - 10, (a.right - a.left + 20) * p, a.bottom - a.top + 20);
            chart.ctx.clip();
            chart.$clipped = true;
        },
        afterDatasetsDraw(chart) {
            if (chart.$clipped) { chart.ctx.restore(); chart.$clipped = false; }
        }
    };

    function smoothReveal(duration) {
        return {
            duration,
            easing: 'easeInOutSine',
            onProgress(anim) {
                if (anim.chart.$revealDone) return;
                anim.chart.$reveal = anim.currentStep / anim.numSteps;
            },
            onComplete(anim) {
                anim.chart.$reveal = 1;
                anim.chart.$revealDone = true;
            }
        };
    }

    function areaDataset(label, data, color, extra) {
        return Object.assign({
            label, data, borderColor: color, borderWidth: 3, tension: 0.4, fill: true, pointRadius: 0,
            pointHoverRadius: 6, pointBackgroundColor: color,
            backgroundColor(c) {
                const a = c.chart.chartArea;
                return a ? gradient(c.chart.ctx, a, color + 'aa', color + '05') : color + '33';
            }
        }, extra);
    }

    const years = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => String(a + i));

    // GDP
    const gdp = [14021, 16483, 18778, 21733, 24163, 27531, 30097, 33143, 35675, 37592, 35181, 36956, 41152, 40100, 41826, 41836];
    makeChart('gdpChart', {
        type: 'line',
        data: { labels: years(2010, 2025), datasets: [areaDataset(isHu ? 'GDP (milliárd $)' : 'GDP (billion $)', gdp, COLORS.teal)] },
        options: {
            animation: smoothReveal(3200),
            interaction: { mode: 'index', intersect: false },
            scales: { y: { beginAtZero: true, ticks: { callback: (v) => fmt(v / 1000, 0) + (isHu ? ' B$' : 'T') } }, x: { grid: { display: false } } }
        }
    });

    // Reserves
    const reserves = [30, 140, 290, 330, 450, 610, 1180, 2070, 3300, 3970, 4930, 6190, 7440, 9580, 11240, 13130, 14900, 16630, 19060, 20910, 21390, 21290, 24150, 23550, 24530, 25580];
    makeChart('reservesChart', {
        type: 'line',
        data: { labels: years(2000, 2025), datasets: [areaDataset(isHu ? 'Állami tartalék (milliárd $)' : 'State reserves (billion $)', reserves, COLORS.gold)] },
        options: {
            animation: smoothReveal(3400),
            interaction: { mode: 'index', intersect: false },
            scales: { y: { beginAtZero: true, ticks: { callback: (v) => fmt(v / 1000, 0) + (isHu ? ' B$' : 'T') } }, x: { grid: { display: false }, ticks: { maxTicksLimit: 9 } } }
        }
    });

    // Household income
    const income = [7.9, 10.3, 12.6, 13.5, 14.9, 17.9, 23.1, 25.8, 28.1, 35.6, 39.0, 45.4, 56.3, 63.7, 68.9, 73.0, 78.1, 82.8, 86.8, 92.5, 95.7, 86.3, 90.8, 99.2, 100.3, 103.0, 103.8];
    makeChart('incomeChart', {
        type: 'bar',
        data: {
            labels: years(1999, 2025),
            datasets: [{
                label: isHu ? 'Jövedelem (ezer $)' : 'Income (thousand $)', data: income, borderRadius: 4,
                backgroundColor(c) { const a = c.chart.chartArea; return a ? gradient(c.chart.ctx, a, COLORS.cyan, COLORS.blue) : COLORS.cyan; }
            }]
        },
        options: {
            animation: { duration: 1800, delay: (c) => c.dataIndex * 50, easing: 'easeOutQuart' },
            scales: { y: { beginAtZero: true }, x: { grid: { display: false }, ticks: { maxTicksLimit: 7 } } }
        }
    });

    // Inflation
    const infl = [0.0, 1.0, 0.4, 0.6, -1.6, -0.8, 0.4, 0.2, -0.6, 1.8, 0.2, -1.4, 0.2, 0.2, -0.2, 0.4, 0.2, -0.2, 0.2, 0.4, 0.6, 0.6, 1.2, 0.4, 0.8, 0.8];
    makeChart('inflationChart', {
        type: 'bar',
        data: {
            labels: years(2000, 2025),
            datasets: [{
                label: isHu ? 'Infláció (%)' : 'Inflation (%)', data: infl, borderRadius: 3,
                backgroundColor: infl.map((v) => (v < 0 ? COLORS.gold : COLORS.teal))
            }]
        },
        options: {
            animation: { duration: 1600, delay: (c) => c.dataIndex * 55, easing: 'easeOutBack' },
            scales: { y: { suggestedMin: -2, suggestedMax: 2 }, x: { grid: { display: false }, ticks: { maxTicksLimit: 7 } } }
        }
    });

    // Sectors
    makeChart('sectorChart', {
        type: 'doughnut',
        data: {
            labels: isHu
                ? ['Egészségügy és oktatás', 'Kereskedelem és logisztika', 'Közigazgatás', 'Egyéb szolgáltatások', 'Infokommunikáció', 'Pénzügyek', 'Ipar', 'Egyéb']
                : ['Healthcare and education', 'Trade and logistics', 'Administration', 'Other services', 'Infocommunication', 'Finance', 'Manufacturing', 'Other'],
            datasets: [{
                data: [22.4, 18.1, 13.9, 11, 10.4, 9, 7.7, 7.5],
                backgroundColor: [COLORS.teal, COLORS.cyan, COLORS.blue, COLORS.gold, COLORS.sky, COLORS.green, '#c95a41', '#8a96a3'],
                borderWidth: 2, borderColor: 'transparent', hoverOffset: 12
            }]
        },
        options: {
            cutout: '58%',
            animation: { animateRotate: true, animateScale: true, duration: 2000, easing: 'easeOutQuart' },
            plugins: { legend: { display: true, position: 'right', labels: { boxWidth: 10, font: { size: 11 } } } }
        }
    });

    // Lorenz
    const lorenz = [0, 0.5, 1.5, 3.5, 7, 11.7, 18.4, 27.8, 40.4, 57.4, 100];
    const lorenzX = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100];
    makeChart('lorenzChart', {
        type: 'line',
        data: {
            labels: lorenzX.map((x) => x + '%'),
            datasets: [
                areaDataset(isHu ? 'Waikiki' : 'Waikiki', lorenz, COLORS.teal, { tension: 0.3, pointRadius: 4 }),
                { label: isHu ? 'Tökéletes egyenlőség' : 'Perfect equality', data: lorenzX, borderColor: COLORS.gold, borderDash: [6, 6], borderWidth: 2, pointRadius: 0, fill: false }
            ]
        },
        options: {
            animation: { duration: 2400, easing: 'easeInOutQuart' },
            interaction: { mode: 'index', intersect: false },
            plugins: { legend: { display: true, position: 'bottom' } },
            scales: {
                y: { min: 0, max: 100, ticks: { callback: (v) => v + '%' }, title: { display: true, text: isHu ? 'Halmozott jövedelem' : 'Cumulative income' } },
                x: { grid: { display: false }, title: { display: true, text: isHu ? 'Népesség (szegényebbtől)' : 'Population (poorest first)' } }
            }
        }
    });

    // Animated horizontal bars
    document.querySelectorAll('.bars').forEach((el) => {
        const rows = JSON.parse(el.dataset.rows);
        const unit = el.dataset.unit;
        const log = el.classList.contains('bars-log');
        const max = Math.max.apply(null, rows.map((r) => r[1]));
        rows.forEach((r, n) => {
            const pct = log ? (Math.log10(r[1] * 10) / Math.log10(max * 10)) * 100 : (r[1] / max) * 100;
            const row = document.createElement('div');
            row.className = 'bar-row';
            row.innerHTML = '<span class="bar-label"></span><span class="bar-track"><span class="bar-fill"></span></span><span class="bar-value" data-count></span>';
            row.querySelector('.bar-label').textContent = r[0];
            row.querySelector('.bar-fill').style.cssText = '--w:' + pct.toFixed(1) + '%;--n:' + n;
            const label = unit === 'x' ? '×' + fmt(r[1], 0) : unit === 'k' ? '$' + fmt(r[1]) + 'k' : fmt(r[1]) + '%';
            row.querySelector('.bar-value').textContent = label;
            row.querySelector('.bar-value').dataset.countText = label;
            el.appendChild(row);
        });
        once(el, () => { el.classList.add('is-in'); }, 0.3);
    });

    // Dots pictogram
    const dots = document.getElementById('dots');
    if (dots) {
        const employed = Number(dots.dataset.employed);
        for (let i = 0; i < 100; i++) {
            const d = document.createElement('span');
            d.className = 'dot' + (i >= employed ? ' off' : '');
            d.style.setProperty('--n', i);
            dots.appendChild(d);
        }
        once(dots, () => dots.classList.add('is-in'), 0.4);
    }

    // Gauges, territory split
    document.querySelectorAll('.ring-card').forEach((c) => once(c, () => c.classList.add('is-in'), 0.4));
    document.querySelectorAll('[data-split]').forEach((c) => once(c, () => c.classList.add('is-in'), 0.5));

    // Dark mode switching
    new MutationObserver(() => {
        charts.forEach((c) => { themeChart(c); c.update('none'); });
    }).observe(root, { attributes: true, attributeFilter: ['class'] });
})();
