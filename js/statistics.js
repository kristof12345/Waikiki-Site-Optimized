/* Statistics Atlas Interactive Visualizations */
(function () {
    'use strict';

    const isHu = (document.documentElement.lang || '').toLowerCase().startsWith('hu');
    const root = document.documentElement;
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches || root.classList.contains('no-reveal');
    const charts = [];

    const COLORS = {
        teal: '#2a8c83',
        cyan: '#20a4c8',
        gold: '#c28a29',
        goldLight: '#f5c46e',
        blue: '#1a528f',
        sky: '#6ba4d9',
        green: '#4e8b5a',
        greenLight: '#88d49e',
        coral: '#c95a41'
    };

    const isDark = () => root.classList.contains('body-dark');
    const ink = () => (isDark() ? '#c2cdd8' : '#38495b');
    const gridColor = () => (isDark() ? 'rgba(255,255,255,0.08)' : 'rgba(22,34,47,0.08)');
    const fmt = (n, d) => n.toLocaleString(isHu ? 'hu-HU' : 'en-US', { maximumFractionDigits: d === undefined ? 1 : d });
    const years = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => String(a + i));

    function once(el, fn, threshold) {
        if (!el) return;
        if (!('IntersectionObserver' in window)) {
            fn(el);
            return;
        }
        const io = new IntersectionObserver((entries) => {
            entries.forEach((e) => {
                if (e.isIntersecting) {
                    fn(e.target);
                    io.unobserve(e.target);
                }
            });
        }, { threshold: threshold || 0.18 });
        io.observe(el);
    }

    /* Cursor-tracking spotlight on cards */
    if (!reduced) {
        document.querySelectorAll('.spotlight-card').forEach((card) => {
            card.addEventListener('pointermove', (e) => {
                const r = card.getBoundingClientRect();
                card.style.setProperty('--mx', (e.clientX - r.left).toFixed(1) + 'px');
                card.style.setProperty('--my', (e.clientY - r.top).toFixed(1) + 'px');
            });
        });
    }

    /* Sticky Chapter Navigation Scroll Spy */
    (function initChapterNav() {
        const pills = Array.from(document.querySelectorAll('#atlasNav .atlas-pill'));
        if (!pills.length) return;
        const sections = pills
            .map((p) => document.querySelector(p.getAttribute('href')))
            .filter(Boolean);

        function setActive(id) {
            pills.forEach((p) => p.classList.toggle('is-active', p.getAttribute('href') === '#' + id));
        }

        if ('IntersectionObserver' in window) {
            const io = new IntersectionObserver((entries) => {
                entries.forEach((e) => {
                    if (e.isIntersecting) setActive(e.target.id);
                });
            }, { rootMargin: '-32% 0px -56% 0px', threshold: 0 });
            sections.forEach((s) => io.observe(s));
        }
    })();

    /* Interactive 1999-2025 Time Machine */
    (function initTimeMachine() {
        const slider = document.getElementById('tmSlider');
        const playBtn = document.getElementById('tmPlayBtn');
        if (!slider || !playBtn) return;

        const yearEl = document.getElementById('tmYear');
        const eraEl = document.getElementById('tmEra');
        const storyEl = document.getElementById('tmStory');
        const gdpEl = document.getElementById('tmGdp');
        const capEl = document.getElementById('tmCapita');
        const resEl = document.getElementById('tmReserves');
        const incEl = document.getElementById('tmIncome');
        const savEl = document.getElementById('tmSavings');
        const gdpBar = document.getElementById('tmGdpBar');
        const capBar = document.getElementById('tmCapitaBar');
        const resBar = document.getElementById('tmReservesBar');
        const incBar = document.getElementById('tmIncomeBar');
        const savBar = document.getElementById('tmSavingsBar');
        const marks = Array.from(document.querySelectorAll('#tmMilestones .tm-mark'));

        /* Annual canonical + interpolated dataset (1999..2025, 27 entries) */
        const gdpB = [75, 190, 420, 820, 1450, 2400, 3850, 6100, 8200, 10400, 12100, 14021, 16483, 18778, 21733, 24163, 27531, 30097, 33143, 35675, 37592, 35181, 36956, 41152, 40100, 41826, 41836];
        const capK = [6.28, 9.4, 13.1, 17.5, 22.8, 25.5, 28.6, 36.2, 44.5, 53.0, 61.2, 69.8, 82.4, 95.1, 108.5, 121.0, 133.0, 141.2, 149.8, 158.0, 163.5, 165.9, 172.4, 184.5, 189.2, 194.8, 196.42];
        const resB = [15, 30, 140, 290, 330, 450, 610, 1180, 2070, 3300, 3970, 4930, 6190, 7440, 9580, 11240, 13130, 14900, 16630, 19060, 20910, 21390, 21290, 24150, 23550, 24530, 25580];
        const incK = [7.9, 10.3, 12.6, 13.5, 14.9, 17.9, 23.1, 25.8, 28.1, 35.6, 39.0, 45.4, 56.3, 63.7, 68.9, 73.0, 78.1, 82.8, 86.8, 92.5, 95.7, 86.3, 90.8, 99.2, 100.3, 103.0, 103.76];
        const savP = [15, 16, 16.6, 17.2, 17.8, 18.4, 19, 19.6, 20.2, 20.8, 21.4, 22, 22.8, 23.6, 24.4, 25.2, 26, 26.4, 26.8, 27.2, 27.6, 28, 28.8, 29.6, 30.4, 31.2, 32];

        function eraInfo(y) {
            if (y <= 2005) {
                return isHu
                    ? ['Alapítási korszak · Intézményépítés', '1999. március 10-én megalakult a független Waikiki Állam. A szuverén pénzrendszer és az oktatási reform megalapozta a gyors felzárkózást.']
                    : ['Founding Era · Institutional Takeoff', 'Founded on 10 March 1999, Waikiki established its Sovereign Money framework and national wealth institutions, sparking rapid capital accumulation.'];
            }
            if (y <= 2011) {
                return isHu
                    ? ['Kontinentális egyesülés · Három tartomány', 'A 2006-os népszavazással Amazónia és Brazília csatlakozott Waikikihez, 8,84 millió négyzetkilométerre és több százmilliós belső piacra bővítve az országot.']
                    : ['Continental Union · Three Provinces', 'Following the 2006 referendum, Amazonia and Brazilia united with Waikiki, creating an 8.84 million km² commonwealth with massive industrial scale.'];
            }
            if (y <= 2017) {
                return isHu
                    ? ['Ipari és technológiai áttörés', 'A kutatás-fejlesztési beruházások, a modern infrastruktúra és a magas hozzáadott értékű export megháromszorozta a nemzeti tartalékokat.']
                    : ['High-Tech Acceleration · Clean Infrastructure', 'Sustained research and development, modern transit corridors and high-value electronics exports pushed per-capita output past 130,000 dollars.'];
            }
            if (y <= 2022) {
                return isHu
                    ? ['Válságálló stabilitás · Vagyonalap', 'A globális kihívások közepette is 1 százalék alatt maradt az infláció, a Nemzeti Vagyonalap pedig átlépte a 21 billió dolláros határt.']
                    : ['Resilient Stability · Sovereign Fortress', 'Even amid global headwinds, inflation stayed anchored inside its narrow corridor while sovereign reserves surpassed 21 trillion dollars.'];
            }
            return isHu
                ? ['Globális csúcs · Fúziós és űrkorszak', '2025-re Waikiki világelső az egy főre jutó GDP-ben, a tiszta fúziós energiára épülő infrastruktúrában és a GDP 61 százalékát meghaladó állami tartalékokban.']
                : ['Global Peak · Fusion and Space Era', 'By 2025, Waikiki leads the world in GDP per capita, clean fusion-backed infrastructure and sovereign reserves exceeding 61 percent of annual output.'];
        }

        function formatMoneyB(b) {
            if (b >= 1000) return '$' + fmt(b / 1000, b >= 10000 ? 1 : 2) + 'T';
            return '$' + fmt(b, 0) + (isHu ? 'Mrd' : 'B');
        }

        function renderYear(year) {
            const i = Math.max(0, Math.min(26, year - 1999));
            yearEl.textContent = String(year);
            const info = eraInfo(year);
            eraEl.textContent = info[0];
            storyEl.textContent = info[1];

            gdpEl.textContent = formatMoneyB(gdpB[i]);
            capEl.textContent = '$' + fmt(Math.round(capK[i] * 1000), 0);
            resEl.textContent = formatMoneyB(resB[i]);
            incEl.textContent = '$' + fmt(Math.round(incK[i] * 1000), 0);
            savEl.textContent = fmt(savP[i], 0) + '%';

            gdpBar.style.width = Math.max(2, (gdpB[i] / 41836) * 100).toFixed(1) + '%';
            capBar.style.width = Math.max(3, (capK[i] / 196.42) * 100).toFixed(1) + '%';
            resBar.style.width = Math.max(2, (resB[i] / 25580) * 100).toFixed(1) + '%';
            incBar.style.width = Math.max(5, (incK[i] / 103.76) * 100).toFixed(1) + '%';
            savBar.style.width = ((savP[i] / 32) * 100).toFixed(1) + '%';

            let closest = marks[0];
            let bestDiff = 999;
            marks.forEach((m) => {
                const diff = Math.abs(Number(m.dataset.year) - year);
                if (diff < bestDiff) {
                    bestDiff = diff;
                    closest = m;
                }
            });
            marks.forEach((m) => m.classList.toggle('is-active', m === closest));
        }

        let timer = null;
        function stopPlay() {
            if (timer) {
                clearInterval(timer);
                timer = null;
            }
            playBtn.classList.remove('is-playing');
            playBtn.setAttribute('aria-pressed', 'false');
            playBtn.querySelector('.tm-play-icon').textContent = '▶';
            playBtn.querySelector('.tm-play-label').textContent = isHu ? 'Lejátszás 1999-2025' : 'Play 1999-2025';
        }

        function startPlay() {
            if (Number(slider.value) >= 2025) {
                slider.value = '1999';
                renderYear(1999);
            }
            playBtn.classList.add('is-playing');
            playBtn.setAttribute('aria-pressed', 'true');
            playBtn.querySelector('.tm-play-icon').textContent = '❚❚';
            playBtn.querySelector('.tm-play-label').textContent = isHu ? 'Szünet' : 'Pause';
            timer = setInterval(() => {
                const next = Number(slider.value) + 1;
                if (next > 2025) {
                    stopPlay();
                    return;
                }
                slider.value = String(next);
                renderYear(next);
            }, 220);
        }

        slider.addEventListener('input', () => {
            stopPlay();
            renderYear(Number(slider.value));
        });

        playBtn.addEventListener('click', () => {
            if (timer) stopPlay();
            else startPlay();
        });

        marks.forEach((m) => {
            m.addEventListener('click', () => {
                stopPlay();
                const y = Number(m.dataset.year);
                slider.value = String(y);
                renderYear(y);
            });
        });

        renderYear(2025);
    })();

    /* Chart.js Plugins: Independent Smooth Sweep + Clean Hover Crosshair + Inflation Band */
    function startSweep(chart, duration) {
        if (!chart) return;
        if (chart.$sweepRaf) {
            cancelAnimationFrame(chart.$sweepRaf);
            chart.$sweepRaf = null;
        }
        if (reduced || !duration) {
            chart.$reveal = 1;
            chart.$revealDone = true;
            chart.draw();
            return;
        }
        chart.$reveal = 0;
        chart.$revealDone = false;
        const start = performance.now();
        function tick(now) {
            const raw = Math.min((now - start) / duration, 1);
            /* Ease-out cubic for silky continuous deceleration */
            const eased = 1 - Math.pow(1 - raw, 3);
            chart.$reveal = eased;
            if (raw < 1) {
                chart.draw();
                chart.$sweepRaf = requestAnimationFrame(tick);
            } else {
                chart.$reveal = 1;
                chart.$revealDone = true;
                chart.$sweepRaf = null;
                chart.draw();
            }
        }
        chart.$sweepRaf = requestAnimationFrame(tick);
    }

    const smoothSweepPlugin = {
        id: 'smoothSweep',
        beforeDatasetsDraw(chart) {
            if (chart.$revealDone || chart.$reveal === undefined || chart.$reveal >= 1) return;
            const a = chart.chartArea;
            if (!a) return;
            const p = chart.$reveal;
            chart.ctx.save();
            chart.ctx.beginPath();
            chart.ctx.rect(a.left - 8, a.top - 14, (a.right - a.left + 16) * p, a.bottom - a.top + 28);
            chart.ctx.clip();
            chart.$clipped = true;
        },
        afterDatasetsDraw(chart) {
            if (chart.$clipped) {
                chart.ctx.restore();
                chart.$clipped = false;
                const a = chart.chartArea;
                const p = chart.$reveal;
                if (a && p > 0.015 && p < 0.985) {
                    const x = a.left + (a.right - a.left) * p;
                    const ctx = chart.ctx;
                    ctx.save();
                    const grad = ctx.createLinearGradient(0, a.top, 0, a.bottom);
                    grad.addColorStop(0, 'rgba(32, 164, 200, 0)');
                    grad.addColorStop(0.5, isDark() ? 'rgba(245, 196, 110, 0.7)' : 'rgba(42, 140, 131, 0.55)');
                    grad.addColorStop(1, 'rgba(32, 164, 200, 0)');
                    ctx.strokeStyle = grad;
                    ctx.lineWidth = 2;
                    ctx.beginPath();
                    ctx.moveTo(x, a.top);
                    ctx.lineTo(x, a.bottom);
                    ctx.stroke();
                    ctx.restore();
                }
            }
        }
    };

    const crosshairPlugin = {
        id: 'crosshair',
        afterDatasetsDraw(chart) {
            if (chart.config.type !== 'line') return;
            if (!chart.$revealDone && chart.$reveal !== undefined && chart.$reveal < 1) return;
            const active = chart.tooltip && chart.tooltip.getActiveElements ? chart.tooltip.getActiveElements() : [];
            if (!active || !active.length) return;
            const x = active[0].element.x;
            const a = chart.chartArea;
            if (!a || x < a.left || x > a.right) return;
            const ctx = chart.ctx;
            ctx.save();
            ctx.beginPath();
            ctx.setLineDash([4, 4]);
            ctx.moveTo(x, a.top);
            ctx.lineTo(x, a.bottom);
            ctx.lineWidth = 1.25;
            ctx.strokeStyle = isDark() ? 'rgba(245, 196, 110, 0.45)' : 'rgba(0, 51, 102, 0.28)';
            ctx.stroke();
            ctx.restore();
        }
    };

    const corridorBandPlugin = {
        id: 'corridorBand',
        beforeDatasetsDraw(chart) {
            if (!chart.$showCorridor) return;
            const a = chart.chartArea;
            const yScale = chart.scales && chart.scales.y;
            if (!a || !yScale) return;
            const yTop = yScale.getPixelForValue(1);
            const yBot = yScale.getPixelForValue(-1);
            const ctx = chart.ctx;
            ctx.save();
            ctx.fillStyle = isDark() ? 'rgba(42, 140, 131, 0.14)' : 'rgba(42, 140, 131, 0.1)';
            ctx.fillRect(a.left, yTop, a.right - a.left, yBot - yTop);
            ctx.setLineDash([5, 5]);
            ctx.strokeStyle = isDark() ? 'rgba(136, 212, 158, 0.4)' : 'rgba(42, 140, 131, 0.45)';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(a.left, yTop);
            ctx.lineTo(a.right, yTop);
            ctx.moveTo(a.left, yBot);
            ctx.lineTo(a.right, yBot);
            ctx.stroke();
            ctx.restore();
        }
    };

    function gradient(ctx, area, from, to) {
        const g = ctx.createLinearGradient(0, area.top, 0, area.bottom);
        g.addColorStop(0, from);
        g.addColorStop(1, to);
        return g;
    }

    function areaDataset(label, data, color, extra) {
        return Object.assign({
            label,
            data,
            borderColor: color,
            borderWidth: 3,
            tension: 0.38,
            fill: true,
            pointRadius: 0,
            pointHoverRadius: 6,
            pointBackgroundColor: color,
            pointHoverBorderColor: '#ffffff',
            pointHoverBorderWidth: 2,
            backgroundColor(c) {
                const a = c.chart.chartArea;
                return a ? gradient(c.chart.ctx, a, color + '88', color + '04') : color + '22';
            }
        }, extra);
    }

    function themeChart(chart) {
        const o = chart.options;
        Object.values(o.scales || {}).forEach((s) => {
            s.ticks = Object.assign(s.ticks || {}, { color: ink(), font: { family: "'Manrope', sans-serif", size: 12 } });
            if (s.grid && s.grid.display !== false) {
                s.grid = Object.assign(s.grid || {}, { color: gridColor() });
            }
            if (s.title) s.title.color = ink();
        });
        if (o.plugins && o.plugins.legend) {
            o.plugins.legend.labels = Object.assign(o.plugins.legend.labels || {}, {
                color: ink(),
                usePointStyle: true,
                font: { family: "'Manrope', sans-serif", size: 12, weight: '600' }
            });
        }
    }

    function makeChart(id, config, opts) {
        const canvas = document.getElementById(id);
        if (!canvas || typeof Chart === 'undefined') return null;
        const sweepMs = opts && opts.sweepMs ? opts.sweepMs : 0;
        const onCreated = opts && opts.onCreated ? opts.onCreated : null;

        config.options = Object.assign({
            responsive: true,
            maintainAspectRatio: false,
            transitions: { active: { animation: { duration: 140 } } }
        }, config.options);
        config.options.plugins = Object.assign({ legend: { display: false } }, config.options.plugins);
        config.options.plugins.tooltip = Object.assign({
            backgroundColor: 'rgba(5, 18, 36, 0.94)',
            titleColor: '#f5c46e',
            bodyColor: '#ffffff',
            borderColor: 'rgba(245, 196, 110, 0.35)',
            borderWidth: 1,
            padding: 12,
            cornerRadius: 10
        }, config.options.plugins.tooltip);

        if (sweepMs > 0) {
            config.options.animation = false;
            config.plugins = (config.plugins || []).concat([smoothSweepPlugin, crosshairPlugin]);
        } else {
            config.plugins = (config.plugins || []).concat([crosshairPlugin]);
            if (reduced) config.options.animation = false;
        }

        once(canvas, () => {
            themeChart({ options: config.options });
            const chart = new Chart(canvas, config);
            if (opts && opts.corridor) chart.$showCorridor = true;
            charts.push(chart);
            if (sweepMs > 0) startSweep(chart, sweepMs);
            if (onCreated) onCreated(chart);
        }, 0.16);
    }

    /* 1. Growth Multi-View Chart */
    const gdpData = [14021, 16483, 18778, 21733, 24163, 27531, 30097, 33143, 35675, 37592, 35181, 36956, 41152, 40100, 41826, 41836];
    const capitaYears = ['1999', '2005', '2010', '2015', '2020', '2025'];
    const capitaData = [6.3, 28.6, 69.8, 133.0, 165.9, 196.4];
    const res10 = [4930, 6190, 7440, 9580, 11240, 13130, 14900, 16630, 19060, 20910, 21390, 21290, 24150, 23550, 24530, 25580];
    const inc10 = [45.4, 56.3, 63.7, 68.9, 73.0, 78.1, 82.8, 86.8, 92.5, 95.7, 86.3, 90.8, 99.2, 100.3, 103.0, 103.8];

    let growthChart = null;
    const growthReadout = document.getElementById('growthChartReadout');
    const growthTitle = document.getElementById('growthChartTitle');

    function growthConfig(mode) {
        if (mode === 'capita') {
            return {
                title: isHu ? 'Egy főre jutó GDP, 1999-2025 (ezer dollár)' : 'GDP Per Capita, 1999 to 2025 (thousand dollars)',
                labels: capitaYears,
                legend: false,
                yTick: (v) => '$' + fmt(v, 0) + (isHu ? 'e' : 'k'),
                datasets: [areaDataset(isHu ? 'Egy főre jutó GDP ($ezer)' : 'GDP Per Capita ($k)', capitaData, COLORS.cyan, { pointRadius: 4 })]
            };
        }
        if (mode === 'indexed') {
            return {
                title: isHu ? 'Indexált növekedés (2010 = 100)' : 'Indexed Comparative Growth (2010 = 100)',
                labels: years(2010, 2025),
                legend: true,
                yTick: (v) => fmt(v, 0),
                datasets: [
                    areaDataset(isHu ? 'Állami tartalék' : 'State Reserves', res10.map((v) => +(v / res10[0] * 100).toFixed(1)), COLORS.gold, { fill: false, pointRadius: 0 }),
                    areaDataset(isHu ? 'Teljes GDP' : 'Total GDP', gdpData.map((v) => +(v / gdpData[0] * 100).toFixed(1)), COLORS.teal, { fill: false, pointRadius: 0 }),
                    areaDataset(isHu ? 'Háztartási jövedelem' : 'Household Income', inc10.map((v) => +(v / inc10[0] * 100).toFixed(1)), COLORS.cyan, { fill: false, pointRadius: 0 })
                ]
            };
        }
        return {
            title: isHu ? 'Teljes GDP, 2010-2025 (milliárd dollár)' : 'Total GDP, 2010 to 2025 (billion dollars)',
            labels: years(2010, 2025),
            legend: false,
            yTick: (v) => '$' + fmt(v / 1000, 0) + 'T',
            datasets: [areaDataset(isHu ? 'GDP (milliárd $)' : 'GDP (billion $)', gdpData, COLORS.teal)]
        };
    }

    const initG = growthConfig('gdp');
    makeChart('gdpChart', {
        type: 'line',
        data: { labels: initG.labels, datasets: initG.datasets },
        options: {
            interaction: { mode: 'index', intersect: false },
            onHover(evt, els, chart) {
                if (!growthReadout || !els.length) return;
                const idx = els[0].index;
                const yr = chart.data.labels[idx];
                const ds = chart.data.datasets[0];
                const val = ds.data[idx];
                const mode = document.querySelector('[data-growth-view].is-active')?.dataset.growthView || 'gdp';
                if (mode === 'gdp') {
                    growthReadout.textContent = (isHu ? 'Kiválasztott év: ' : 'Selected year: ') + yr + ' · $' + fmt(val / 1000, 2) + 'T';
                } else if (mode === 'capita') {
                    growthReadout.textContent = (isHu ? 'Kiválasztott év: ' : 'Selected year: ') + yr + ' · $' + fmt(val, 1) + (isHu ? ' ezer / fő' : 'k per resident');
                } else {
                    growthReadout.textContent = yr + ' · ' + chart.data.datasets.map((d) => d.label + ': ' + fmt(d.data[idx], 0)).join('  |  ');
                }
            },
            scales: {
                y: { beginAtZero: true, ticks: { callback: initG.yTick } },
                x: { grid: { display: false } }
            }
        }
    }, {
        sweepMs: 1850,
        onCreated(c) { growthChart = c; }
    });

    document.querySelectorAll('[data-growth-view]').forEach((btn) => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('[data-growth-view]').forEach((b) => {
                const on = b === btn;
                b.classList.toggle('is-active', on);
                b.setAttribute('aria-selected', on ? 'true' : 'false');
            });
            const cfg = growthConfig(btn.dataset.growthView);
            if (growthTitle) growthTitle.textContent = cfg.title;
            if (growthReadout) growthReadout.textContent = isHu ? 'Vigye az egeret az idővonal fölé az éves adatok megtekintéséhez.' : 'Hover across the timeline to inspect annual figures.';
            if (!growthChart) return;
            growthChart.data.labels = cfg.labels;
            growthChart.data.datasets = cfg.datasets;
            growthChart.options.plugins.legend.display = cfg.legend;
            growthChart.options.scales.y.ticks.callback = cfg.yTick;
            themeChart(growthChart);
            growthChart.update('none');
            startSweep(growthChart, 1250);
        });
    });

    /* 1b. Stock Market Candlestick Chart (WNX) with volume */
    const stockYearly = [
        [1000, 1310, 960, 1240, 118], [1240, 1500, 1180, 1450, 131], [1450, 1780, 1400, 1720, 147],
        [1720, 2100, 1650, 2040, 163], [2040, 2480, 1980, 2390, 181], [2390, 2900, 2320, 2810, 199],
        [2810, 3350, 2700, 3270, 214], [3270, 3950, 3200, 3880, 236], [3880, 4400, 3500, 3720, 268],
        [3720, 4600, 3650, 4510, 252], [4510, 4750, 3300, 3980, 341], [3980, 5200, 3900, 5050, 297],
        [5050, 6300, 4950, 6180, 322], [6180, 6400, 5200, 5600, 355], [5600, 6900, 5500, 6720, 318],
        [6720, 8100, 6600, 7900, 389]
    ];

    const stockUp = '#2f9e6b';
    const stockDown = '#d4563f';
    let stockChart = null;
    const stockReadout = document.getElementById('stockReadout');
    const stockChip = document.getElementById('stockChip');

    function stockLabels() {
        return years(2010, 2025);
    }

    function stockLine(data, label, idx) {
        const c = data[idx];
        const prev = idx > 0 ? data[idx - 1][3] : c[0];
        const chg = ((c[3] - prev) / prev) * 100;
        const sign = chg >= 0 ? '+' : '';
        return label + '  ' + (isHu ? 'Nyitó ' : 'O ') + fmt(c[0], 0) + '  ' + (isHu ? 'Max ' : 'H ') + fmt(c[1], 0) + '  ' + (isHu ? 'Min ' : 'L ') + fmt(c[2], 0) + '  ' + (isHu ? 'Záró ' : 'C ') + fmt(c[3], 0) + '  (' + sign + fmt(chg, 1) + '%)  ' + (isHu ? 'Forgalom ' : 'Vol ') + fmt(c[4], 0) + (isHu ? ' Mrd WUD' : 'B WUD');
    }

    function setStockReadout(data, labels, idx) {
        if (!stockReadout) return;
        stockReadout.textContent = stockLine(data, labels[idx], idx);
        const c = data[idx];
        stockReadout.classList.toggle('is-down', c[3] < c[0]);
    }

    const candlePlugin = {
        id: 'candles',
        afterDatasetsDraw(chart) {
            const data = chart.$candles;
            if (!data) return;
            const x = chart.scales.x;
            const y = chart.scales.y;
            const ctx = chart.ctx;
            const step = x.getPixelForValue(1) - x.getPixelForValue(0);
            const w = Math.max(4, Math.min(step * 0.62, 26));
            ctx.save();
            data.forEach((c, i) => {
                const px = x.getPixelForValue(i);
                const up = c[3] >= c[0];
                const col = up ? stockUp : stockDown;
                ctx.strokeStyle = col;
                ctx.fillStyle = col;
                ctx.lineWidth = 1.6;
                ctx.beginPath();
                ctx.moveTo(px, y.getPixelForValue(c[1]));
                ctx.lineTo(px, y.getPixelForValue(c[2]));
                ctx.stroke();
                const yo = y.getPixelForValue(c[0]);
                const yc = y.getPixelForValue(c[3]);
                const top = Math.min(yo, yc);
                const h = Math.max(2, Math.abs(yo - yc));
                ctx.fillRect(px - w / 2, top, w, h);
            });
            /* last price line */
            const last = data[data.length - 1][3];
            const ly = y.getPixelForValue(last);
            const a = chart.chartArea;
            ctx.setLineDash([4, 4]);
            ctx.lineWidth = 1;
            ctx.strokeStyle = isDark() ? 'rgba(245,196,110,0.7)' : 'rgba(0,51,102,0.55)';
            ctx.beginPath();
            ctx.moveTo(a.left, ly);
            ctx.lineTo(a.right, ly);
            ctx.stroke();
            ctx.setLineDash([]);
            ctx.restore();
        }
    };

    function buildStock() {
        const canvas = document.getElementById('stockChart');
        if (!canvas || typeof Chart === 'undefined') return;
        if (stockChart) {
            const k = charts.indexOf(stockChart);
            if (k > -1) charts.splice(k, 1);
            if (stockChart.$sweepRaf) cancelAnimationFrame(stockChart.$sweepRaf);
            stockChart.destroy();
            stockChart = null;
        }
        const data = stockYearly;
        const labels = stockLabels();
        const lows = data.map((c) => c[2]);
        const highs = data.map((c) => c[1]);
        const maxVol = Math.max.apply(null, data.map((c) => c[4]));
        const cfg = {
            type: 'bar',
            data: {
                labels,
                datasets: [
                    { label: 'WNX', data: data.map((c) => [c[2], c[1]]), backgroundColor: 'rgba(0,0,0,0)', borderWidth: 0, grouped: false, yAxisID: 'y', barPercentage: 0.6 },
                    {
                        label: isHu ? 'Forgalom' : 'Volume',
                        data: data.map((c) => c[4]),
                        backgroundColor: data.map((c) => (c[3] >= c[0] ? 'rgba(47,158,107,0.32)' : 'rgba(212,86,63,0.32)')),
                        borderWidth: 0,
                        grouped: false,
                        yAxisID: 'yv',
                        barPercentage: 0.6
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: false,
                interaction: { mode: 'index', intersect: false },
                transitions: { active: { animation: { duration: 0 } } },
                onHover(evt, els, chart) {
                    if (els.length) setStockReadout(data, labels, els[0].index);
                },
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        enabled: false
                    }
                },
                scales: {
                    y: {
                        position: 'right',
                        min: Math.floor((Math.min.apply(null, lows) * 0.82) / 100) * 100,
                        max: Math.ceil((Math.max.apply(null, highs) * 1.04) / 100) * 100,
                        ticks: { callback: (v) => fmt(v, 0) }
                    },
                    yv: { display: false, position: 'left', min: 0, max: maxVol * 4.2, grid: { display: false } },
                    x: { grid: { display: false }, ticks: { autoSkip: false, maxRotation: 90, minRotation: 0, font: { size: 11 } } }
                }
            },
            plugins: [candlePlugin, smoothSweepPlugin, crosshairPlugin]
        };
        themeChart(cfg);
        stockChart = new Chart(canvas, cfg);
        stockChart.$candles = data;
        charts.push(stockChart);
        const last = data[data.length - 1];
        const first = data[0][0];
        if (stockChip) {
            const total = ((last[3] - first) / first) * 100;
            stockChip.textContent = 'WNX ' + fmt(last[3], 0) + ' ▲ ' + (total >= 0 ? '+' : '') + fmt(total, 0) + '%';
        }
        setStockReadout(data, labels, data.length - 1);
        startSweep(stockChart, 1900);
    }

    once(document.getElementById('stockChart'), () => buildStock(), 0.16);

    /* 2. State Reserves Chart + Vault Strip Interaction */
    const reservesData = [30, 140, 290, 330, 450, 610, 1180, 2070, 3300, 3970, 4930, 6190, 7440, 9580, 11240, 13130, 14900, 16630, 19060, 20910, 21390, 21290, 24150, 23550, 24530, 25580];
    const reservesReadout = document.getElementById('reservesReadout');
    makeChart('reservesChart', {
        type: 'line',
        data: { labels: years(2000, 2025), datasets: [areaDataset(isHu ? 'Állami tartalék (milliárd $)' : 'State Reserves (billion $)', reservesData, COLORS.gold)] },
        options: {
            interaction: { mode: 'index', intersect: false },
            onHover(evt, els, chart) {
                if (!reservesReadout || !els.length) return;
                const idx = els[0].index;
                const yr = chart.data.labels[idx];
                const v = reservesData[idx];
                const formatted = v >= 1000 ? '$' + fmt(v / 1000, 2) + 'T' : '$' + fmt(v, 0) + (isHu ? ' Mrd' : 'B');
                reservesReadout.textContent = yr + ' · ' + formatted + (isHu ? ' állami tartalék' : ' in sovereign reserves');
            },
            scales: {
                y: { beginAtZero: true, ticks: { callback: (v) => '$' + fmt(v / 1000, 0) + 'T' } },
                x: { grid: { display: false }, ticks: { maxTicksLimit: 9 } }
            }
        }
    }, { sweepMs: 1950 });

    const vaultStrip = document.getElementById('vaultStrip');
    if (vaultStrip) {
        const focusVault = (key) => {
            vaultStrip.classList.toggle('has-focus', !!key);
            vaultStrip.querySelectorAll('[data-vault]').forEach((el) => {
                el.classList.toggle('is-lit', el.dataset.vault === key);
            });
        };
        vaultStrip.querySelectorAll('[data-vault]').forEach((el) => {
            el.addEventListener('mouseenter', () => focusVault(el.dataset.vault));
            el.addEventListener('mouseleave', () => focusVault(null));
        });
    }

    /* 3. Household Income Bar Chart (Level / Annual Change) */
    const incomeData = [7.9, 10.3, 12.6, 13.5, 14.9, 17.9, 23.1, 25.8, 28.1, 35.6, 39.0, 45.4, 56.3, 63.7, 68.9, 73.0, 78.1, 82.8, 86.8, 92.5, 95.7, 86.3, 90.8, 99.2, 100.3, 103.0, 103.8];
    const incomeChange = incomeData.slice(1).map((v, i) => +(((v - incomeData[i]) / incomeData[i]) * 100).toFixed(1));
    const incomeDelta = incomeData.slice(1).map((v, i) => +(v - incomeData[i]).toFixed(1));
    let incomeChart = null;
    const incomeTitle = document.getElementById('incomeChartTitle');

    function buildIncome(mode) {
        const canvas = document.getElementById('incomeChart');
        if (!canvas || typeof Chart === 'undefined') return;
        if (incomeChart) {
            const idx = charts.indexOf(incomeChart);
            if (idx > -1) charts.splice(idx, 1);
            incomeChart.destroy();
            incomeChart = null;
        }
        const isChange = mode === 'change';
        if (incomeTitle) {
            incomeTitle.textContent = isChange
                ? (isHu ? 'Éves jövedelemváltozás, 2000-2025 (%)' : 'Annual Income Change, 2000 to 2025 (%)')
                : (isHu ? 'Medián háztartási jövedelem (ezer dollár)' : 'Median Household Income (thousand dollars)');
        }
        const cfg = {
            type: 'bar',
            data: isChange
                ? {
                    labels: years(2000, 2025),
                    datasets: [{
                        label: isHu ? 'Éves változás (%)' : 'Annual Change (%)',
                        data: incomeChange,
                        borderRadius: 4,
                        backgroundColor: incomeChange.map((v) => (v < 0 ? COLORS.coral : COLORS.teal))
                    }]
                }
                : {
                    labels: years(1999, 2025),
                    datasets: [{
                        label: isHu ? 'Medián jövedelem (ezer $)' : 'Median Income (thousand $)',
                        data: incomeData,
                        borderRadius: 5,
                        backgroundColor(c) {
                            const a = c.chart.chartArea;
                            return a ? gradient(c.chart.ctx, a, COLORS.cyan, COLORS.blue) : COLORS.cyan;
                        }
                    }]
                },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: reduced ? false : { duration: 1100, delay: (c) => c.dataIndex * 28, easing: 'easeOutQuart' },
                transitions: { active: { animation: { duration: 140 } } },
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        backgroundColor: 'rgba(5, 18, 36, 0.94)',
                        titleColor: '#f5c46e',
                        padding: 12,
                        cornerRadius: 10,
                        callbacks: {
                            label(ctx) {
                                const v = ctx.parsed.y;
                                if (isChange) {
                                    const d = incomeDelta[ctx.dataIndex];
                                    const s = v >= 0 ? '+' : '';
                                    const ds = d >= 0 ? '+' : '';
                                    return (isHu ? 'Változás: ' : 'Change: ') + s + fmt(v, 1) + '% (' + ds + '$' + fmt(d, 1) + (isHu ? 'e)' : 'k)');
                                }
                                return (isHu ? 'Medián: $' : 'Median: $') + fmt(v, 1) + (isHu ? 'e' : 'k');
                            }
                        }
                    }
                },
                scales: {
                    y: isChange
                        ? { ticks: { callback: (v) => (v > 0 ? '+' : '') + v + '%' } }
                        : { beginAtZero: true, ticks: { callback: (v) => '$' + v + (isHu ? 'e' : 'k') } },
                    x: { grid: { display: false }, ticks: { maxTicksLimit: 7 } }
                }
            }
        };
        themeChart(cfg);
        incomeChart = new Chart(canvas, cfg);
        charts.push(incomeChart);
    }

    once(document.getElementById('incomeChart'), () => buildIncome('value'), 0.16);

    document.querySelectorAll('[data-income-view]').forEach((btn) => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('[data-income-view]').forEach((b) => {
                const on = b === btn;
                b.classList.toggle('is-active', on);
                b.setAttribute('aria-selected', on ? 'true' : 'false');
            });
            buildIncome(btn.dataset.incomeView);
        });
    });

    /* 4. Inflation Corridor / Price Indices Dual Chart */
    const inflData = [0.0, 1.0, 0.4, 0.6, -1.6, -0.8, 0.4, 0.2, -0.6, 1.8, 0.2, -1.4, 0.2, 0.2, -0.2, 0.4, 0.2, -0.2, 0.2, 0.4, 0.6, 0.6, 1.2, 0.4, 0.8, 0.8];
    let stabilityChart = null;
    const stabilityTitle = document.getElementById('stabilityChartTitle');

    function buildStability(mode) {
        const canvas = document.getElementById('inflationChart');
        if (!canvas || typeof Chart === 'undefined') return;
        if (stabilityChart) {
            const idx = charts.indexOf(stabilityChart);
            if (idx > -1) charts.splice(idx, 1);
            if (stabilityChart.$sweepRaf) cancelAnimationFrame(stabilityChart.$sweepRaf);
            stabilityChart.destroy();
            stabilityChart = null;
        }
        if (mode === 'indices') {
            if (stabilityTitle) stabilityTitle.textContent = isHu ? 'Árindexek összehasonlítása (2010 = 100)' : 'Price Indices Comparison (2010 = 100)';
            const cfg = {
                type: 'line',
                data: {
                    labels: ['2010', '2013', '2016', '2019', '2022', '2025'],
                    datasets: [
                        areaDataset(isHu ? 'Fogyasztói (CPI)' : 'Consumer (CPI)', [100, 99, 99.4, 99.8, 102.2, 104.1], COLORS.teal, { fill: false, pointRadius: 4 }),
                        areaDataset(isHu ? 'Termelői (PPI)' : 'Producer (PPI)', [100, 105, 112, 120, 126, 132], COLORS.cyan, { fill: false, pointRadius: 4 }),
                        areaDataset(isHu ? 'Lakásárindex (HPI)' : 'Housing (HPI)', [100, 131.1, 158.4, 175.7, 177.7, 172.7], COLORS.gold, { fill: false, pointRadius: 4 })
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: false,
                    interaction: { mode: 'index', intersect: false },
                    transitions: { active: { animation: { duration: 140 } } },
                    plugins: {
                        legend: { display: true, position: 'bottom' },
                        tooltip: { backgroundColor: 'rgba(5, 18, 36, 0.94)', titleColor: '#f5c46e', padding: 12, cornerRadius: 10 }
                    },
                    scales: {
                        y: { min: 90, max: 190 },
                        x: { grid: { display: false } }
                    }
                },
                plugins: [smoothSweepPlugin, crosshairPlugin]
            };
            themeChart(cfg);
            stabilityChart = new Chart(canvas, cfg);
            charts.push(stabilityChart);
            startSweep(stabilityChart, 1250);
        } else {
            if (stabilityTitle) stabilityTitle.textContent = isHu ? 'Inflációs sáv, 2000-2025 (%)' : 'Inflation Corridor, 2000 to 2025 (%)';
            const cfg = {
                type: 'bar',
                data: {
                    labels: years(2000, 2025),
                    datasets: [{
                        label: isHu ? 'Éves infláció (%)' : 'Annual Inflation (%)',
                        data: inflData,
                        borderRadius: 4,
                        backgroundColor: inflData.map((v) => (v < 0 ? COLORS.gold : COLORS.teal))
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: reduced ? false : { duration: 1100, delay: (c) => c.dataIndex * 30, easing: 'easeOutQuart' },
                    transitions: { active: { animation: { duration: 140 } } },
                    plugins: {
                        legend: { display: false },
                        tooltip: { backgroundColor: 'rgba(5, 18, 36, 0.94)', titleColor: '#f5c46e', padding: 12, cornerRadius: 10 }
                    },
                    scales: {
                        y: { suggestedMin: -2, suggestedMax: 2, ticks: { callback: (v) => v + '%' } },
                        x: { grid: { display: false }, ticks: { maxTicksLimit: 7 } }
                    }
                },
                plugins: [corridorBandPlugin]
            };
            themeChart(cfg);
            stabilityChart = new Chart(canvas, cfg);
            stabilityChart.$showCorridor = true;
            stabilityChart.update('none');
            charts.push(stabilityChart);
        }
    }

    once(document.getElementById('inflationChart'), () => buildStability('inflation'), 0.16);

    document.querySelectorAll('[data-stability-view]').forEach((btn) => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('[data-stability-view]').forEach((b) => {
                const on = b === btn;
                b.classList.toggle('is-active', on);
                b.setAttribute('aria-selected', on ? 'true' : 'false');
            });
            buildStability(btn.dataset.stabilityView);
        });
    });

    /* 5. Trade Flow Interactive Isolator */
    (function initTradeFlow() {
        const svg = document.getElementById('tradeFlowSvg');
        const readout = document.getElementById('tradeReadout');
        const pills = Array.from(document.querySelectorAll('#exportPills .exp-pill'));
        if (!svg) return;

        const descriptions = isHu
            ? {
                electronics: 'Elektronika: 28% részesedés (~543 milliárd dollár) — csúcstechnológiai chipek, robotikai rendszerek és precíziós műszerek.',
                energy: 'Üzemanyagok és energia: 21% részesedés (~407 milliárd dollár) — tiszta energiatechnológia és stratégiai energiahordozók.',
                pharma: 'Gyógyszeripar: 11% részesedés (~213 milliárd dollár) — fejlett biotechnológiai és orvosi készítmények.',
                aerospace: 'Repülő- és űripar: 11% részesedés (~213 milliárd dollár) — polgári repülőgépek, műholdak és űrtechnikai modulok.',
                machinery: 'Gépipar: 10% részesedés (~194 milliárd dollár) — ipari automatizálási és gyártósori berendezések.',
                other: 'Egyéb kivitel: 19% részesedés (~369 milliárd dollár) — vegyipar, prémium élelmiszeripar és speciális anyagok.'
            }
            : {
                electronics: 'Electronics: 28% share (~$543B) — precision semiconductors, automation systems and robotics.',
                energy: 'Fuels and Energy: 21% share (~$407B) — clean power systems and strategic energy exports.',
                pharma: 'Pharmaceuticals: 11% share (~$213B) — advanced medical therapies and biotechnology.',
                aerospace: 'Aircraft and Spacecraft: 11% share (~$213B) — commercial aviation, orbital launch hardware and satellites.',
                machinery: 'Machinery: 10% share (~$194B) — industrial manufacturing and precision engineering equipment.',
                other: 'Other Exports: 19% share (~$369B) — specialty materials, chemicals and high-value consumer goods.'
            };
        const defaultText = readout ? readout.textContent : '';

        function focus(key) {
            svg.classList.toggle('has-focus', !!key);
            svg.querySelectorAll('[data-export]').forEach((el) => {
                el.classList.toggle('is-lit', el.dataset.export === key);
            });
            pills.forEach((p) => p.classList.toggle('is-lit', p.dataset.export === key));
            if (readout) readout.textContent = key && descriptions[key] ? descriptions[key] : defaultText;
        }

        pills.forEach((p) => {
            p.addEventListener('mouseenter', () => focus(p.dataset.export));
            p.addEventListener('mouseleave', () => focus(null));
            p.addEventListener('click', () => focus(p.classList.contains('is-lit') ? null : p.dataset.export));
        });

        svg.querySelectorAll('.tf-node').forEach((node) => {
            node.addEventListener('mouseenter', () => focus(node.dataset.export));
            node.addEventListener('mouseleave', () => focus(null));
        });
    })();

    /* 6. Sector Doughnut with Dynamic Center KPI */
    const sectorCenter = document.getElementById('sectorCenter');
    const sectorLabels = isHu
        ? ['Egészségügy és oktatás', 'Kereskedelem és logisztika', 'Közigazgatás', 'Egyéb szolgáltatások', 'Infokommunikáció', 'Pénzügyek', 'Ipar', 'Egyéb']
        : ['Healthcare and Education', 'Trade and Logistics', 'Administration', 'Other Services', 'Infocommunication', 'Finance', 'Manufacturing', 'Other'];
    const sectorValues = [22.4, 18.1, 13.9, 11.0, 10.4, 9.0, 7.7, 7.5];

    makeChart('sectorChart', {
        type: 'doughnut',
        data: {
            labels: sectorLabels,
            datasets: [{
                data: sectorValues,
                backgroundColor: [COLORS.teal, COLORS.cyan, COLORS.blue, COLORS.gold, COLORS.sky, COLORS.green, COLORS.coral, '#8697a8'],
                borderWidth: 2,
                borderColor: 'transparent',
                hoverOffset: 10
            }]
        },
        options: {
            cutout: '62%',
            animation: { animateRotate: true, animateScale: true, duration: 1500, easing: 'easeOutQuart' },
            onHover(evt, els) {
                if (!sectorCenter) return;
                if (els.length) {
                    const idx = els[0].index;
                    sectorCenter.querySelector('strong').textContent = fmt(sectorValues[idx], 1) + '%';
                    sectorCenter.querySelector('span').textContent = sectorLabels[idx];
                } else {
                    sectorCenter.querySelector('strong').textContent = '94%';
                    sectorCenter.querySelector('span').textContent = isHu ? 'Foglalkoztatott' : 'Employed';
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: window.innerWidth <= 860 ? 'bottom' : 'right',
                    labels: { boxWidth: 10, padding: 12 }
                }
            }
        }
    });

    /* 7. Lorenz Curve (with 10% included!) + Gini/Savings Switcher */
    const lorenzVals = [0, 0.5, 1.5, 3.5, 7.0, 11.7, 18.4, 27.8, 40.4, 57.4, 100];
    const lorenzX = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100];
    let distChart = null;
    const distTitle = document.getElementById('distChartTitle');

    function buildDistribution(mode) {
        const canvas = document.getElementById('lorenzChart');
        if (!canvas || typeof Chart === 'undefined') return;
        if (distChart) {
            const idx = charts.indexOf(distChart);
            if (idx > -1) charts.splice(idx, 1);
            if (distChart.$sweepRaf) cancelAnimationFrame(distChart.$sweepRaf);
            distChart.destroy();
            distChart = null;
        }
        if (mode === 'gini') {
            if (distTitle) distTitle.textContent = isHu ? 'Gini-együttható és megtakarítási ráta (2000-2025)' : 'Gini Coefficient and Savings Rate (2000-2025)';
            const cfg = {
                type: 'line',
                data: {
                    labels: ['2000', '2005', '2010', '2015', '2020', '2025'],
                    datasets: [
                        areaDataset(isHu ? 'Megtakarítási ráta (%)' : 'Savings Rate (%)', [16, 19, 22, 26, 28, 32], COLORS.teal, { yAxisID: 'y', pointRadius: 4 }),
                        areaDataset(isHu ? 'Gini-együttható' : 'Gini Coefficient', [0.38, 0.40, 0.43, 0.45, 0.48, 0.44], COLORS.gold, { yAxisID: 'y1', fill: false, pointRadius: 4 })
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: false,
                    interaction: { mode: 'index', intersect: false },
                    transitions: { active: { animation: { duration: 140 } } },
                    plugins: {
                        legend: { display: true, position: 'bottom' },
                        tooltip: { backgroundColor: 'rgba(5, 18, 36, 0.94)', titleColor: '#f5c46e', padding: 12, cornerRadius: 10 }
                    },
                    scales: {
                        y: { position: 'left', min: 10, max: 40, ticks: { callback: (v) => v + '%' } },
                        y1: { position: 'right', min: 0.3, max: 0.55, grid: { drawOnChartArea: false }, ticks: { callback: (v) => v.toFixed(2) } },
                        x: { grid: { display: false } }
                    }
                },
                plugins: [smoothSweepPlugin, crosshairPlugin]
            };
            themeChart(cfg);
            distChart = new Chart(canvas, cfg);
            charts.push(distChart);
            startSweep(distChart, 1250);
        } else {
            if (distTitle) distTitle.textContent = isHu ? 'Lorenz-görbe (vagyoneloszlás)' : 'Lorenz Curve (Wealth Distribution)';
            const cfg = {
                type: 'line',
                data: {
                    labels: lorenzX.map((x) => x + '%'),
                    datasets: [
                        areaDataset('Waikiki', lorenzVals, COLORS.teal, { tension: 0.3, pointRadius: 4, pointHoverRadius: 7 }),
                        {
                            label: isHu ? 'Tökéletes egyenlőség' : 'Perfect Equality',
                            data: lorenzX,
                            borderColor: COLORS.gold,
                            borderDash: [6, 6],
                            borderWidth: 2,
                            pointRadius: 0,
                            fill: '-1',
                            backgroundColor: isDark() ? 'rgba(245, 196, 110, 0.08)' : 'rgba(194, 138, 41, 0.08)'
                        }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: false,
                    interaction: { mode: 'index', intersect: false },
                    transitions: { active: { animation: { duration: 140 } } },
                    plugins: {
                        legend: { display: true, position: 'bottom' },
                        tooltip: { backgroundColor: 'rgba(5, 18, 36, 0.94)', titleColor: '#f5c46e', padding: 12, cornerRadius: 10 }
                    },
                    scales: {
                        y: {
                            min: 0,
                            max: 100,
                            ticks: { callback: (v) => v + '%' },
                            title: { display: true, text: isHu ? 'Halmozott vagyon' : 'Cumulative Wealth' }
                        },
                        x: {
                            grid: { display: false },
                            title: { display: true, text: isHu ? 'Népesség (alsó percentilistől)' : 'Population (Lowest to Highest)' }
                        }
                    }
                },
                plugins: [smoothSweepPlugin, crosshairPlugin]
            };
            themeChart(cfg);
            distChart = new Chart(canvas, cfg);
            charts.push(distChart);
            startSweep(distChart, 1650);
        }
    }

    once(document.getElementById('lorenzChart'), () => buildDistribution('lorenz'), 0.16);

    document.querySelectorAll('[data-dist-view]').forEach((btn) => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('[data-dist-view]').forEach((b) => {
                const on = b === btn;
                b.classList.toggle('is-active', on);
                b.setAttribute('aria-selected', on ? 'true' : 'false');
            });
            buildDistribution(btn.dataset.distView);
        });
    });

    /* 8. Animated Horizontal Bars + Budget Filter + Lorenz Linkage */
    document.querySelectorAll('.bars').forEach((el) => {
        const rows = JSON.parse(el.dataset.rows);
        const unit = el.dataset.unit;
        const max = Math.max.apply(null, rows.map((r) => r[1]));
        rows.forEach((r, n) => {
            const pct = (r[1] / max) * 100;
            const row = document.createElement('div');
            row.className = 'bar-row';
            if (r[2]) row.dataset.cat = r[2];
            row.dataset.index = String(n);
            row.innerHTML = '<span class="bar-label"></span><span class="bar-track"><span class="bar-fill"></span></span><span class="bar-value"></span>';
            row.querySelector('.bar-label').textContent = r[0];
            row.querySelector('.bar-fill').style.cssText = '--w:' + pct.toFixed(1) + '%;--n:' + n;
            const label = unit === 'k' ? '$' + fmt(r[1]) + (isHu ? 'e' : 'k') : fmt(r[1]) + '%';
            row.querySelector('.bar-value').textContent = label;
            el.appendChild(row);
        });
        once(el, () => el.classList.add('is-in'), 0.22);
    });

    /* Link Share Bars hover to Lorenz Curve point */
    const shareBars = document.getElementById('shareBars');
    if (shareBars) {
        shareBars.querySelectorAll('.bar-row').forEach((row) => {
            const lorenzIdx = Number(row.dataset.index) + 2;
            row.addEventListener('mouseenter', () => {
                const mode = document.querySelector('[data-dist-view].is-active')?.dataset.distView || 'lorenz';
                if (!distChart || mode !== 'lorenz' || !distChart.$revealDone) return;
                if (lorenzIdx < lorenzVals.length) {
                    distChart.setActiveElements([{ datasetIndex: 0, index: lorenzIdx }]);
                    distChart.tooltip.setActiveElements([{ datasetIndex: 0, index: lorenzIdx }], { x: 0, y: 0 });
                    distChart.update('none');
                }
            });
            row.addEventListener('mouseleave', () => {
                if (!distChart || !distChart.$revealDone) return;
                distChart.setActiveElements([]);
                distChart.tooltip.setActiveElements([], { x: 0, y: 0 });
                distChart.update('none');
            });
        });
    }

    /* Budget Category Filter */
    const budgetBars = document.getElementById('budgetBars');
    const budgetNote = document.getElementById('budgetFilterNote');
    const budgetNotes = isHu
        ? {
            all: 'Az összes főbb költségvetési tétel, a kiadások 97 százaléka.',
            human: 'Humán tőke (egészségügy, oktatás, nyugdíjak, kultúra): összesen 52% költségvetési arány.',
            future: 'Innováció és infrastruktúra (K+F és stratégiai fejlesztések): összesen 30% költségvetési arány.',
            state: 'Állam és biztonság (honvédelem, közigazgatás, közbiztonság): összesen 15% költségvetési arány.'
        }
        : {
            all: 'Showing all major allocations representing 97 percent of core public expenditure.',
            human: 'Human Capital (healthcare, education, pensions and culture): 52 percent combined share.',
            future: 'Innovation and Infrastructure (research, development and strategic public works): 30 percent combined share.',
            state: 'State and Safety (defense, administration and public safety): 15 percent combined share.'
        };

    document.querySelectorAll('[data-budget-cat]').forEach((btn) => {
        btn.addEventListener('click', () => {
            const cat = btn.dataset.budgetCat;
            document.querySelectorAll('[data-budget-cat]').forEach((b) => {
                const on = b === btn;
                b.classList.toggle('is-active', on);
                b.setAttribute('aria-selected', on ? 'true' : 'false');
            });
            if (budgetBars) {
                budgetBars.querySelectorAll('.bar-row').forEach((row) => {
                    const match = cat === 'all' || row.dataset.cat === cat;
                    row.classList.toggle('is-dimmed', !match);
                    row.classList.toggle('is-highlighted', cat !== 'all' && match);
                });
            }
            if (budgetNote && budgetNotes[cat]) budgetNote.textContent = budgetNotes[cat];
        });
    });

    /* 9. Interactive 100-Resident Workforce Matrix */
    (function initWorkforceDots() {
        const dots = document.getElementById('dots');
        const legend = document.getElementById('dotsLegend');
        const readout = document.getElementById('dotsReadout');
        if (!dots) return;

        const employed = Number(dots.dataset.employed) || 94;
        const pub = Number(dots.dataset.public) || 36;
        let mode = 'status';

        for (let i = 0; i < 100; i++) {
            const d = document.createElement('span');
            d.className = 'dot' + (i >= employed ? ' off' : '');
            d.dataset.idx = String(i);
            d.style.setProperty('--n', String(i));
            d.addEventListener('mouseenter', () => {
                if (!readout) return;
                if (i >= employed) {
                    readout.textContent = isHu
                        ? 'Álláskereső (a munkaképes korúak 6%-a) — átmeneti mobilitás és továbbképzés.'
                        : 'Seeking work (6% of working-age residents) — transitional mobility and retraining.';
                } else if (mode === 'sector' && i < pub) {
                    readout.textContent = isHu
                        ? 'Állami szektor (36%) — egészségügy, oktatás, kutatás és közigazgatás.'
                        : 'Public sector (36%) — healthcare, education, research and civil administration.';
                } else if (mode === 'sector') {
                    readout.textContent = isHu
                        ? 'Magán- és szolgáltató szektor (58%) — technológia, pénzügy, kereskedelem és ipar.'
                        : 'Private and service sector (58%) — technology, finance, trade and manufacturing.';
                } else {
                    readout.textContent = isHu
                        ? 'Aktív foglalkoztatott (94%) — garantált munkalehetőség és magas termelékenység.'
                        : 'Actively employed (94%) — supported by guaranteed employment and modern industry.';
                }
            });
            dots.appendChild(d);
        }

        once(dots, () => dots.classList.add('is-in'), 0.25);

        document.querySelectorAll('[data-dots-mode]').forEach((btn) => {
            btn.addEventListener('click', () => {
                mode = btn.dataset.dotsMode;
                document.querySelectorAll('[data-dots-mode]').forEach((b) => {
                    const on = b === btn;
                    b.classList.toggle('is-active', on);
                    b.setAttribute('aria-selected', on ? 'true' : 'false');
                });
                dots.querySelectorAll('.dot').forEach((d) => {
                    const idx = Number(d.dataset.idx);
                    d.classList.toggle('is-private', mode === 'sector' && idx >= pub && idx < employed);
                });
                if (legend) {
                    if (mode === 'sector') {
                        legend.innerHTML = isHu
                            ? '<span><i class="lg lg-a"></i>Állami · 36%</span><span><i class="lg lg-c"></i>Magán · 58%</span><span><i class="lg lg-b"></i>Álláskereső · 6%</span>'
                            : '<span><i class="lg lg-a"></i>Public · 36%</span><span><i class="lg lg-c"></i>Private · 58%</span><span><i class="lg lg-b"></i>Seeking work · 6%</span>';
                    } else {
                        legend.innerHTML = isHu
                            ? '<span><i class="lg lg-a"></i>Foglalkoztatott · 94%</span><span><i class="lg lg-b"></i>Álláskereső · 6%</span>'
                            : '<span><i class="lg lg-a"></i>Employed · 94%</span><span><i class="lg lg-b"></i>Seeking work · 6%</span>';
                    }
                }
            });
        });
    })();

    /* 10. Interactive Three-Province Morphing Bar and Linked Cards */
    (function initProvinces() {
        const split = document.getElementById('provinceSplit');
        const legend = document.getElementById('provinceLegend');
        const title = document.getElementById('provBarTitle');
        const sub = document.getElementById('provBarSub');
        const cards = Array.from(document.querySelectorAll('.province-card'));
        if (!split) return;

        const metrics = {
            area: {
                title: isHu ? 'Területi megoszlás (8 840 000 km²)' : 'Territory Distribution (8,840,000 km²)',
                sub: isHu ? 'Waikiki tartomány ad otthont a fővárosnak, míg Amazónia és Brazília a dél-amerikai szárazföldön terül el.' : 'Waikiki Province anchors the capital while Amazonia and Brazilia span the South American mainland.',
                segs: [
                    { w: 3.3, label: isHu ? '293 000 km²' : '293,000 km²', leg: isHu ? 'Waikiki tartomány · 3,3%' : 'Waikiki Province · 3.3%' },
                    { w: 48.7, label: isHu ? '4 305 000 km²' : '4,305,000 km²', leg: isHu ? 'Amazónia · 48,7%' : 'Amazonia · 48.7%' },
                    { w: 48.0, label: isHu ? '4 242 000 km²' : '4,242,000 km²', leg: isHu ? 'Brazília · 48,0%' : 'Brazilia · 48.0%' }
                ]
            },
            pop: {
                title: isHu ? 'Népesség megoszlása (212,0 millió fő)' : 'Population Distribution (212.0 Million)',
                sub: isHu ? 'Brazília tartomány adja a nemzet népességének felét, míg Waikiki tartomány a legsűrűbben lakott régió.' : 'Brazilia accounts for half of the nation\'s residents while Waikiki Province has the highest population density.',
                segs: [
                    { w: 6.4, label: isHu ? '13,5M fő' : '13.5M', leg: isHu ? 'Waikiki tartomány · 6,4%' : 'Waikiki Province · 6.4%' },
                    { w: 43.5, label: isHu ? '92,3M fő' : '92.3M', leg: isHu ? 'Amazónia · 43,5%' : 'Amazonia · 43.5%' },
                    { w: 50.1, label: isHu ? '106,2M fő' : '106.2M', leg: isHu ? 'Brazília · 50,1%' : 'Brazilia · 50.1%' }
                ]
            },
            gdp: {
                title: isHu ? 'Gazdasági kibocsátás aránya (~$41,8T GDP)' : 'Economic Output Share (~$41.8T GDP)',
                sub: isHu ? 'Waikiki tartományban a legmagasabb az egy főre jutó GDP ($229 532), míg Brazília a teljes GDP közel 48%-át termeli.' : 'Waikiki Province leads in GDP per capita ($229,532) while Brazilia generates nearly 48 percent of total output.',
                segs: [
                    { w: 7.4, label: isHu ? '$3,1T' : '$3.1T', leg: isHu ? 'Waikiki tartomány · 7,4%' : 'Waikiki Province · 7.4%' },
                    { w: 44.8, label: isHu ? '$18,7T' : '$18.7T', leg: isHu ? 'Amazónia · 44,8%' : 'Amazonia · 44.8%' },
                    { w: 47.8, label: isHu ? '$20,0T' : '$20.0T', leg: isHu ? 'Brazília · 47,8%' : 'Brazilia · 47.8%' }
                ]
            }
        };

        const spans = Array.from(split.querySelectorAll('span'));
        document.querySelectorAll('[data-prov-metric]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const m = metrics[btn.dataset.provMetric];
                if (!m) return;
                document.querySelectorAll('[data-prov-metric]').forEach((b) => {
                    const on = b === btn;
                    b.classList.toggle('is-active', on);
                    b.setAttribute('aria-selected', on ? 'true' : 'false');
                });
                if (title) title.textContent = m.title;
                if (sub) sub.textContent = m.sub;
                m.segs.forEach((s, idx) => {
                    if (!spans[idx]) return;
                    spans[idx].style.setProperty('--w', String(s.w));
                    const b = spans[idx].querySelector('b');
                    if (b) b.textContent = s.label;
                });
                if (legend) {
                    const cls = ['lg-waikiki', 'lg-amazonia', 'lg-brazilia'];
                    legend.innerHTML = m.segs
                        .map((s, idx) => '<span><i class="lg ' + cls[idx] + '"></i>' + s.leg + '</span>')
                        .join('');
                }
            });
        });

        function focusProv(prov) {
            split.classList.toggle('has-focus', !!prov);
            spans.forEach((s) => s.classList.toggle('is-lit', s.dataset.prov === prov));
            cards.forEach((c) => c.classList.toggle('is-lit', c.dataset.prov === prov));
        }

        cards.forEach((c) => {
            c.addEventListener('mouseenter', () => focusProv(c.dataset.prov));
            c.addEventListener('mouseleave', () => focusProv(null));
        });
        spans.forEach((s) => {
            s.addEventListener('mouseenter', () => focusProv(s.dataset.prov));
            s.addEventListener('mouseleave', () => focusProv(null));
        });
    })();

    /* 11. Trigger Gauges and Split Bars on Scroll */
    document.querySelectorAll('.ring-card').forEach((c) => once(c, () => c.classList.add('is-in'), 0.25));
    document.querySelectorAll('[data-split]').forEach((c) => once(c, () => c.classList.add('is-in'), 0.25));

    /* 12. Dark Mode Live Chart Re-Theming */
    new MutationObserver(() => {
        charts.forEach((c) => {
            themeChart(c);
            c.update('none');
        });
    }).observe(root, { attributes: true, attributeFilter: ['class'] });
})();
