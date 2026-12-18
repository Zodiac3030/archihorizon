<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ArchiHorizon — 자동 업데이트 건축 트렌드 & 미래 분석</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" />
  <style>
    body { font-family: 'Pretendard', sans-serif; background-color: #f8fafc; color: #0f172a; }
  </style>
</head>
<body class="min-h-screen">
  <header class="bg-slate-900 text-white sticky top-0 z-20 shadow">
    <div class="max-w-6xl mx-auto px-4 py-4 flex flex-wrap justify-between items-center gap-2">
      <div>
        <h1 class="text-xl font-bold tracking-tight">ARCHIHORIZON</h1>
        <p class="text-xs text-slate-400">국내외 건축 기사 자동 스크랩 · 키워드 분석 · AI 미래 예측</p>
      </div>
      <div class="text-xs bg-slate-800 px-3 py-1.5 rounded-full text-emerald-400 font-medium" id="updatedAt">
        데이터 불러오는 중...
      </div>
    </div>
  </header>

  <main class="max-w-6xl mx-auto px-4 py-8 space-y-8">
    <!-- AI 미래 방향성 리포트 -->
    <section id="reportSection" class="bg-white rounded-2xl shadow-sm border border-slate-200 p-6 hidden">
      <div class="flex items-center gap-2 mb-3">
        <span class="px-2.5 py-1 text-xs font-semibold bg-indigo-100 text-indigo-700 rounded-md">AI FUTURE FORECAST</span>
        <span class="text-xs text-slate-500">최근 스크랩 기사 기반 자동 생성</span>
      </div>
      <h2 id="reportHeadline" class="text-2xl font-bold text-slate-900 mb-4"></h2>

      <div class="grid md:grid-cols-3 gap-4 mb-6">
        <div class="bg-slate-50 p-4 rounded-xl border border-slate-100">
          <div class="text-xs font-bold text-indigo-600 mb-1">단기 (1~2년)</div>
          <p id="outlookShort" class="text-sm text-slate-700 leading-relaxed"></p>
        </div>
        <div class="bg-slate-50 p-4 rounded-xl border border-slate-100">
          <div class="text-xs font-bold text-indigo-600 mb-1">중기 (3~5년)</div>
          <p id="outlookMid" class="text-sm text-slate-700 leading-relaxed"></p>
        </div>
        <div class="bg-slate-50 p-4 rounded-xl border border-slate-100">
          <div class="text-xs font-bold text-indigo-600 mb-1">장기 (10년 후)</div>
          <p id="outlookLong" class="text-sm text-slate-700 leading-relaxed"></p>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-6 text-sm">
        <div>
          <h3 class="font-bold text-slate-800 mb-2">🔍 포착된 작은 변화 신호 (Weak Signals)</h3>
          <ul id="weakSignals" class="list-disc pl-5 space-y-1 text-slate-600"></ul>
        </div>
        <div class="space-y-3">
          <div>
            <h3 class="font-bold text-slate-800 mb-1">🌏 해외 vs 국내 흐름 비교</h3>
            <p id="globalVsKorea" class="text-slate-600 leading-relaxed"></p>
          </div>
          <div class="bg-amber-50 border border-amber-200 p-3 rounded-xl">
            <h3 class="font-bold text-amber-900 text-xs mb-1">💡 건축 인사이트</h3>
            <p id="actionTip" class="text-amber-800 text-xs leading-relaxed"></p>
          </div>
        </div>
      </div>
    </section>

    <!-- 키워드 차트 & 필터 -->
    <section class="grid md:grid-cols-3 gap-6">
      <div class="bg-white rounded-2xl shadow-sm border border-slate-200 p-5 md:col-span-2">
        <h3 class="font-bold text-slate-800 mb-3">📊 상위 건축 키워드 트렌드</h3>
        <div class="h-56"><canvas id="keywordChart"></canvas></div>
      </div>
      <div class="bg-white rounded-2xl shadow-sm border border-slate-200 p-5 flex flex-col justify-between">
        <div>
          <h3 class="font-bold text-slate-800 mb-3">🏷️ 키워드별 모아보기</h3>
          <div id="keywordButtons" class="flex flex-wrap gap-2"></div>
        </div>
        <div class="mt-4 pt-4 border-t border-slate-100 flex gap-2">
          <button onclick="setRegion('ALL')" class="region-btn flex-1 py-1.5 text-xs font-semibold rounded-lg bg-slate-900 text-white">전체</button>
          <button onclick="setRegion('국내')" class="region-btn flex-1 py-1.5 text-xs font-semibold rounded-lg bg-slate-100 text-slate-700">국내</button>
          <button onclick="setRegion('해외')" class="region-btn flex-1 py-1.5 text-xs font-semibold rounded-lg bg-slate-100 text-slate-700">해외</button>
        </div>
      </div>
    </section>

    <!-- 기사 피드 -->
    <section>
      <div class="flex justify-between items-center mb-4">
        <h3 class="text-lg font-bold text-slate-900">📰 스크랩된 국내외 건축 기사 (<span id="articleCount">0</span>)</h3>
      </div>
      <div id="articleGrid" class="grid md:grid-cols-2 lg:grid-cols-3 gap-5"></div>
    </section>
  </main>

  <script>
    let allArticles = [];
    let selectedKeyword = 'ALL';
    let selectedRegion = 'ALL';

    async function init() {
      try {
        const res = await fetch('./data/news_data.json?t=' + Date.now());
        if (!res.ok) throw new Error('아직 데이터 파일이 생성되지 않았습니다.');
        const data = await res.json();

        document.getElementById('updatedAt').textContent = `마지막 자동 업데이트: ${data.updated_at || '대기 중'}`;
        allArticles = data.articles || [];

        if (data.future_report) renderReport(data.future_report);
        renderKeywordsAndChart();
        renderArticles();
      } catch (err) {
        document.getElementById('updatedAt').textContent = '초기 데이터 대기 중';
        document.getElementById('articleGrid').innerHTML =
          `<div class="col-span-full bg-white p-8 rounded-2xl text-center text-slate-500 border border-dashed border-slate-300">
            GitHub Actions를 한 번 실행하면 <code>data/news_data.json</code>이 자동 생성되며 기사가 표시됩니다.
          </div>`;
      }
    }

    function renderReport(r) {
      document.getElementById('reportSection').classList.remove('hidden');
      document.getElementById('reportHeadline').textContent = r.headline;
      document.getElementById('outlookShort').textContent = r.outlook_short;
      document.getElementById('outlookMid').textContent = r.outlook_mid;
      document.getElementById('outlookLong').textContent = r.outlook_long;
      document.getElementById('globalVsKorea').textContent = r.global_vs_korea;
      document.getElementById('actionTip').textContent = r.action_tip;
      document.getElementById('weakSignals').innerHTML = (r.weak_signals || []).map(s => `<li>${s}</li>`).join('');
    }

    function renderKeywordsAndChart() {
      const counts = {};
      allArticles.forEach(a => (a.keywords || []).forEach(k => counts[k] = (counts[k] || 0) + 1));
      const sorted = Object.entries(counts).sort((a, b) => b[1] - a[1]);

      const btnContainer = document.getElementById('keywordButtons');
      btnContainer.innerHTML = `<button onclick="setKeyword('ALL')" class="px-2.5 py-1 text-xs rounded-full font-medium ${selectedKeyword === 'ALL' ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700'}">전체</button>` +
        sorted.slice(0, 12).map(([k, c]) =>
          `<button onclick="setKeyword('${k}')" class="px-2.5 py-1 text-xs rounded-full font-medium ${selectedKeyword === k ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700 hover:bg-slate-200'}">#${k} (${c})</button>`
        ).join('');

      const top8 = sorted.slice(0, 8);
      new Chart(document.getElementById('keywordChart'), {
        type: 'bar',
        data: {
          labels: top8.map(x => '#' + x[0]),
          datasets: [{ label: '기사 수', data: top8.map(x => x[1]), backgroundColor: '#4f46e5', borderRadius: 6 }]
        },
        options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } } }
      });
    }

    function setKeyword(k) {
      selectedKeyword = k;
      renderArticles();
      // 버튼 스타일 갱신
      document.querySelectorAll('#keywordButtons button').forEach(btn => {
        const isTarget = (k === 'ALL' && btn.textContent === '전체') || btn.textContent.startsWith('#' + k + ' ');
        btn.className = `px-2.5 py-1 text-xs rounded-full font-medium ${isTarget ? 'bg-indigo-600 text-white' : 'bg-slate-100 text-slate-700 hover:bg-slate-200'}`;
      });
    }

    function setRegion(r) {
      selectedRegion = r;
      renderArticles();
      document.querySelectorAll('.region-btn').forEach(btn => {
        const isTarget = (r === 'ALL' && btn.textContent === '전체') || btn.textContent === r;
        btn.className = `region-btn flex-1 py-1.5 text-xs font-semibold rounded-lg ${isTarget ? 'bg-slate-900 text-white' : 'bg-slate-100 text-slate-700'}`;
      });
    }

    function renderArticles() {
      const filtered = allArticles.filter(a => {
        const matchK = selectedKeyword === 'ALL' || (a.keywords || []).includes(selectedKeyword);
        const matchR = selectedRegion === 'ALL' || a.region === selectedRegion;
        return matchK && matchR;
      });

      document.getElementById('articleCount').textContent = filtered.length;
      document.getElementById('articleGrid').innerHTML = filtered.map(a => `
        <article class="bg-white rounded-2xl shadow-sm border border-slate-200 p-5 flex flex-col justify-between hover:shadow-md transition">
          <div>
            <div class="flex justify-between items-center text-xs mb-2">
              <span class="px-2 py-0.5 rounded font-semibold ${a.region === '국내' ? 'bg-emerald-50 text-emerald-700' : 'bg-sky-50 text-sky-700'}">${a.region} · ${a.source}</span>
              <span class="text-slate-400">${(a.published || '').slice(0, 16)}</span>
            </div>
            <h4 class="font-bold text-slate-900 mb-2 leading-snug">${a.title_ko}</h4>
            <p class="text-sm text-slate-600 leading-relaxed mb-4">${a.summary}</p>
          </div>
          <div>
            <div class="flex flex-wrap gap-1.5 mb-3">
              ${(a.keywords || []).map(k => `<span class="text-xs px-2 py-0.5 bg-slate-100 text-slate-600 rounded-md">#${k}</span>`).join('')}
            </div>
            <a href="${a.link}" target="_blank" rel="noopener noreferrer" class="text-xs font-semibold text-indigo-600 hover:underline">원문 기사 읽기 →</a>
          </div>
        </article>
      `).join('');
    }

    init();
  </script>
</body>
</html>
