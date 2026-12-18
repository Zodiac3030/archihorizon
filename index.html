<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ArchiHorizon — 자동 업데이트 건축 트렌드 & AI 설계 리서치</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" />
  <style>
    body { font-family: 'Pretendard', sans-serif; background-color: #f8fafc; color: #0f172a; }
    .tab-active { background-color: #0f172a; color: #ffffff; }
    .tab-inactive { background-color: #ffffff; color: #475569; }
  </style>
</head>
<body class="min-h-screen pb-16">
  <!-- 헤더 -->
  <header class="bg-slate-900 text-white sticky top-0 z-30 shadow">
    <div class="max-w-6xl mx-auto px-4 py-4 flex flex-wrap justify-between items-center gap-3">
      <div>
        <h1 class="text-xl font-bold tracking-tight">ARCHIHORIZON</h1>
        <p class="text-xs text-slate-400">국내외 건축 기사 자동 스크랩 · 맞춤 설계 매칭 · 도면/사진 AI 분석</p>
      </div>
      <div class="flex items-center gap-2">
        <div class="text-xs bg-slate-800 px-3 py-1.5 rounded-full text-emerald-400 font-medium" id="updatedAt">
          데이터 불러오는 중...
        </div>
        <button onclick="openApiKeyModal()" id="apiKeyStatusBtn"
          class="text-xs bg-indigo-600 hover:bg-indigo-500 px-3 py-1.5 rounded-full font-semibold transition">
          🔑 API 키 설정
        </button>
      </div>
    </div>
  </header>

  <!-- 상단 네비게이션 탭 -->
  <div class="max-w-6xl mx-auto px-4 pt-6">
    <div class="inline-flex flex-wrap gap-2 bg-slate-200/70 p-1.5 rounded-xl">
      <button onclick="switchTab('feed')" id="tab-feed" class="tab-active px-4 py-2 text-sm font-semibold rounded-lg transition">
        📰 트렌드 피드 & 미래 분석
      </button>
      <button onclick="switchTab('project')" id="tab-project" class="tab-inactive px-4 py-2 text-sm font-semibold rounded-lg transition">
        📐 내 설계 프로젝트 매칭
      </button>
      <button onclick="switchTab('vision')" id="tab-vision" class="tab-inactive px-4 py-2 text-sm font-semibold rounded-lg transition">
        🏛️ 사진·도면 케이스 스터디
      </button>
    </div>
  </div>

  <main class="max-w-6xl mx-auto px-4 py-6">
    <!-- ==================== TAB 1: 트렌드 피드 & 미래 분석 ==================== -->
    <div id="view-feed" class="space-y-8">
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
    </div>

    <!-- ==================== TAB 2: 내 설계 프로젝트 맞춤 매칭 ==================== -->
    <div id="view-project" class="hidden space-y-6">
      <section class="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
        <h2 class="text-xl font-bold text-slate-900 mb-1">📐 내 설계 프로젝트 맞춤 기사 매칭</h2>
        <p class="text-sm text-slate-500 mb-5">현재 진행 중인 스튜디오 과제나 공모전 주제를 입력하면, 스크랩된 국내외 기사 중 바로 참고할 만한 레퍼런스와 설계 적용 팁을 뽑아줍니다.</p>

        <div class="grid md:grid-cols-2 gap-4 mb-4">
          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1.5">프로젝트 제목 / 주제</label>
            <input id="projTitle" type="text" placeholder="예: 도심 속 친환경 목조 파빌리온 / 경사로가 있는 명상 공간"
              class="w-full px-3.5 py-2.5 text-sm border border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500" />
          </div>
          <div>
            <label class="block text-xs font-bold text-slate-700 mb-1.5">핵심 키워드 / 재료 / 고민 지점</label>
            <input id="projKeywords" type="text" placeholder="예: 중목구조, 자연채광, 타공벽, 동선 유도, 친환경 외피"
              class="w-full px-3.5 py-2.5 text-sm border border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500" />
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <button onclick="runProjectMatching()" id="matchBtn"
            class="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-semibold rounded-xl transition">
            ✨ 맞춤 기사 매칭 & 설계 팁 분석
          </button>
          <span id="matchStatus" class="text-xs text-slate-500"></span>
        </div>
      </section>

      <section id="matchResults" class="space-y-4"></section>
    </div>

    <!-- ==================== TAB 3: 사진·도면 멀티모달 케이스 스터디 ==================== -->
    <div id="view-vision" class="hidden space-y-6">
      <section class="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
        <h2 class="text-xl font-bold text-slate-900 mb-1">🏛️ 건축 사진·도면 멀티모달 케이스 스터디</h2>
        <p class="text-sm text-slate-500 mb-5">기사에서 본 인상적인 건축 사진, 입면도, 평면도를 올리면 AI가 매스·파사드·채광·동선 관점으로 분해해 케이스 스터디 노트로 저장해 줍니다.</p>

        <div class="grid md:grid-cols-2 gap-6">
          <div>
            <label class="block text-xs font-bold text-slate-700 mb-2">건축 이미지 업로드 (사진, 평면도, 단면도, 다이어그램)</label>
            <div id="dropZone" onclick="document.getElementById('imageInput').click()"
              class="border-2 border-dashed border-slate-300 hover:border-indigo-400 rounded-2xl p-6 text-center cursor-pointer transition bg-slate-50">
              <input type="file" id="imageInput" accept="image/*" class="hidden" onchange="handleImageSelect(event)" />
              <img id="imagePreview" class="hidden max-h-56 mx-auto rounded-xl mb-3 object-contain" />
              <div id="uploadPlaceholder" class="py-6">
                <p class="text-sm font-semibold text-slate-700">클릭해서 이미지 선택</p>
                <p class="text-xs text-slate-400 mt-1">PNG, JPG, WEBP 지원</p>
              </div>
            </div>
          </div>

          <div class="flex flex-col justify-between space-y-4">
            <div class="space-y-3">
              <div>
                <label class="block text-xs font-bold text-slate-700 mb-1.5">건물명 / 출처 (선택)</label>
                <input id="caseTitle" type="text" placeholder="예: 빌라 사보아 / ArchDaily 목조 도서관"
                  class="w-full px-3.5 py-2 text-sm border border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500" />
              </div>
              <div>
                <label class="block text-xs font-bold text-slate-700 mb-1.5">특히 집중해서 보고 싶은 포인트 (선택)</label>
                <textarea id="caseFocus" rows="3" placeholder="예: 파사드 루버 디테일과 내부 채광 방식, 경사로 동선 위주로 분석해 줘"
                  class="w-full px-3.5 py-2 text-sm border border-slate-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500"></textarea>
              </div>
            </div>
            <div class="flex items-center gap-3">
              <button onclick="runVisionAnalysis()" id="visionBtn"
                class="px-5 py-2.5 bg-slate-900 hover:bg-slate-800 text-white text-sm font-semibold rounded-xl transition">
                🔍 AI 케이스 스터디 분석 & 저장
              </button>
              <span id="visionStatus" class="text-xs text-slate-500"></span>
            </div>
          </div>
        </div>
      </section>

      <!-- 저장된 케이스 스터디 아카이브 -->
      <section>
        <div class="flex justify-between items-center mb-3">
          <h3 class="text-lg font-bold text-slate-900">📚 내 케이스 스터디 노트 (<span id="caseCount">0</span>)</h3>
        </div>
        <div id="caseStudyList" class="grid md:grid-cols-2 gap-5"></div>
      </section>
    </div>
  </main>

  <!-- API 키 설정 모달 -->
  <div id="apiKeyModal" class="fixed inset-0 bg-black/50 z-50 hidden items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-md w-full p-6 shadow-xl">
      <h3 class="text-lg font-bold text-slate-900 mb-2">🔑 Gemini API 키 설정</h3>
      <p class="text-xs text-slate-500 leading-relaxed mb-4">
        2번(프로젝트 매칭)과 3번(이미지 케이스 스터디) 기능에 사용됩니다. 입력한 키는 서버로 전송되지 않고 <strong>현재 내 브라우저(localStorage)에만 안전하게 저장</strong>됩니다.
      </p>
      <input id="apiKeyInput" type="password" placeholder="AIza..."
        class="w-full px-3.5 py-2.5 text-sm border border-slate-300 rounded-xl mb-4 focus:outline-none focus:ring-2 focus:ring-indigo-500" />
      <div class="flex justify-end gap-2">
        <button onclick="closeApiKeyModal()" class="px-4 py-2 text-xs font-semibold text-slate-600 hover:bg-slate-100 rounded-lg">닫기</button>
        <button onclick="saveApiKey()" class="px-4 py-2 text-xs font-semibold bg-indigo-600 text-white hover:bg-indigo-700 rounded-lg">저장</button>
      </div>
    </div>
  </div>

  <script>
    let allArticles = [];
    let selectedKeyword = 'ALL';
    let selectedRegion = 'ALL';
    let selectedImageBase64 = null;
    let selectedImageMime = null;

    // 초기화
    async function init() {
      updateApiKeyBadge();
      loadSavedProject();
      renderCaseStudies();

      try {
        const res = await fetch('./data/news_data.json?t=' + Date.now());
        if (!res.ok) throw new Error('데이터 파일 대기 중');
        const data = await res.json();

        document.getElementById('updatedAt').textContent = `마지막 업데이트: ${data.updated_at || '대기 중'}`;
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

    // 탭 전환
    function switchTab(tab) {
      ['feed', 'project', 'vision'].forEach(t => {
        document.getElementById('view-' + t).classList.toggle('hidden', t !== tab);
        const btn = document.getElementById('tab-' + t);
        btn.className = (t === tab ? 'tab-active' : 'tab-inactive') + ' px-4 py-2 text-sm font-semibold rounded-lg transition';
      });
    }

    // API 키 관리
    function getApiKey() { return localStorage.getItem('archihorizon_gemini_key') || ''; }
    function updateApiKeyBadge() {
      const btn = document.getElementById('apiKeyStatusBtn');
      if (getApiKey()) {
        btn.textContent = '🔑 API 키 연결됨';
        btn.className = 'text-xs bg-emerald-600 hover:bg-emerald-500 px-3 py-1.5 rounded-full font-semibold transition';
      } else {
        btn.textContent = '🔑 API 키 설정';
        btn.className = 'text-xs bg-indigo-600 hover:bg-indigo-500 px-3 py-1.5 rounded-full font-semibold transition';
      }
    }
    function openApiKeyModal() {
      document.getElementById('apiKeyInput').value = getApiKey();
      document.getElementById('apiKeyModal').classList.remove('hidden');
      document.getElementById('apiKeyModal').classList.add('flex');
    }
    function closeApiKeyModal() {
      document.getElementById('apiKeyModal').classList.add('hidden');
      document.getElementById('apiKeyModal').classList.remove('flex');
    }
    function saveApiKey() {
      const val = document.getElementById('apiKeyInput').value.trim();
      if (val) localStorage.setItem('archihorizon_gemini_key', val);
      else localStorage.removeItem('archihorizon_gemini_key');
      updateApiKeyBadge();
      closeApiKeyModal();
    }

    // Gemini API 호출 공용 함수
    async function callGemini(parts, jsonMode = true) {
      const key = getApiKey();
      if (!key) {
        openApiKeyModal();
        throw new Error('먼저 우측 상단에서 Gemini API 키를 입력해 주세요.');
      }
      const body = { contents: [{ parts }] };
      if (jsonMode) body.generationConfig = { responseMimeType: "application/json" };

      const res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${key}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error?.message || 'Gemini API 호출 실패');
      const text = data.candidates?.[0]?.content?.parts?.[0]?.text || '';
      return jsonMode ? JSON.parse(text) : text;
    }

    // ==================== TAB 1 렌더링 ====================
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

    // ==================== TAB 2: 내 설계 프로젝트 매칭 ====================
    function loadSavedProject() {
      document.getElementById('projTitle').value = localStorage.getItem('archi_proj_title') || '';
      document.getElementById('projKeywords').value = localStorage.getItem('archi_proj_keywords') || '';
    }

    async function runProjectMatching() {
      const title = document.getElementById('projTitle').value.trim();
      const keywords = document.getElementById('projKeywords').value.trim();
      const statusEl = document.getElementById('matchStatus');
      const resultEl = document.getElementById('matchResults');

      if (!title) { alert('프로젝트 제목이나 주제를 입력해 주세요.'); return; }
      if (!allArticles.length) { alert('아직 스크랩된 기사가 없습니다. GitHub Actions를 먼저 실행해 주세요.'); return; }

      localStorage.setItem('archi_proj_title', title);
      localStorage.setItem('archi_proj_keywords', keywords);

      statusEl.textContent = 'AI가 내 프로젝트와 가장 관련 높은 기사를 분석 중입니다...';
      document.getElementById('matchBtn').disabled = true;

      try {
        const sample = allArticles.slice(0, 30).map((a, i) => ({
          id: i, title: a.title_ko, source: a.source, link: a.link, summary: a.summary, keywords: a.keywords
        }));

        const prompt = `
당신은 건축 설계 스튜디오 튜터입니다.
사용자가 진행 중인 설계 프로젝트:
- 주제: ${title}
- 핵심 키워드/고민: ${keywords || '없음'}

아래 스크랩된 건축 기사 목록 중 이 프로젝트에 가장 영감이나 실질적 참고가 될 기사 3~4건을 골라 JSON 배열로 반환하세요.
각 항목 형식:
{
  "title": "기사 제목",
  "source": "매체명",
  "link": "원문 링크",
  "relevance_reason": "내 프로젝트와 어떤 점이 연결되는지 1~2문장",
  "design_tip": "이 기사에서 차용할 수 있는 구체적인 공간·재료·디테일 적용 아이디어"
}

기사 목록:
${JSON.stringify(sample)}
`;
        const matches = await callGemini([{ text: prompt }], true);
        resultEl.innerHTML = matches.map((m, idx) => `
          <div class="bg-white rounded-2xl shadow-sm border border-indigo-100 p-5">
            <div class="flex justify-between items-start gap-2 mb-2">
              <span class="px-2.5 py-0.5 text-xs font-bold bg-indigo-100 text-indigo-700 rounded-md">추천 레퍼런스 #${idx + 1} · ${m.source}</span>
              <a href="${m.link}" target="_blank" rel="noopener noreferrer" class="text-xs font-semibold text-indigo-600 hover:underline">원문 보기 →</a>
            </div>
            <h3 class="font-bold text-slate-900 text-base mb-2">${m.title}</h3>
            <p class="text-sm text-slate-600 mb-3"><strong>연결 포인트:</strong> ${m.relevance_reason}</p>
            <div class="bg-slate-50 border border-slate-200 rounded-xl p-3 text-sm text-slate-800">
              <span class="font-bold text-indigo-700">💡 설계 적용 팁:</span> ${m.design_tip}
            </div>
          </div>
        `).join('');
        statusEl.textContent = `완료! ${matches.length}건의 맞춤 레퍼런스를 찾았습니다.`;
      } catch (err) {
        statusEl.textContent = '오류: ' + err.message;
      } finally {
        document.getElementById('matchBtn').disabled = false;
      }
    }

    // ==================== TAB 3: 사진·도면 멀티모달 분석 ====================
    function handleImageSelect(e) {
      const file = e.target.files[0];
      if (!file) return;
      selectedImageMime = file.type;
      const reader = new FileReader();
      reader.onload = () => {
        const dataUrl = reader.result;
        selectedImageBase64 = dataUrl.split(',')[1];
        const preview = document.getElementById('imagePreview');
        preview.src = dataUrl;
        preview.classList.remove('hidden');
        document.getElementById('uploadPlaceholder').classList.add('hidden');
      };
      reader.readAsDataURL(file);
    }

    async function runVisionAnalysis() {
      const statusEl = document.getElementById('visionStatus');
      if (!selectedImageBase64) { alert('먼저 건축 사진이나 도면 이미지를 선택해 주세요.'); return; }

      const caseTitle = document.getElementById('caseTitle').value.trim() || '건축 케이스 스터디';
      const caseFocus = document.getElementById('caseFocus').value.trim();

      statusEl.textContent = 'AI가 이미지의 매스·파사드·채광·동선을 분석 중입니다...';
      document.getElementById('visionBtn').disabled = true;

      try {
        const prompt = `
당신은 건축 설계 및 사례 조사(Case Study) 전문가입니다.
첨부된 건축 이미지(사진, 도면, 다이어그램 등)를 건축적 관점으로 정밀 분석하여 아래 JSON 형식으로 답변하세요.
${caseFocus ? `사용자 요청 분석 포인트: ${caseFocus}` : ''}

JSON 형식:
{
  "summary": "이 건축물/도면의 핵심 인상 및 특징 1~2문장",
  "mass_form": "매스 구성, 비례, 형태적 특징",
  "facade_material": "파사드 디자인, 외피, 재료 및 구조적 특징",
  "light_space": "채광 방식, 개구부, 공간감 및 분위기",
  "circulation": "동선 체계, 진입 방식 또는 프로그램 배치 특징",
  "takeaway": "건축 설계 학생/실무자가 본인 작업에 차용해 볼 만한 핵심 아이디어"
}
`;
        const analysis = await callGemini([
          { text: prompt },
          { inlineData: { mimeType: selectedImageMime, data: selectedImageBase64 } }
        ], true);

        const saved = JSON.parse(localStorage.getItem('archi_case_studies') || '[]');
        saved.unshift({
          id: Date.now(),
          title: caseTitle,
          date: new Date().toLocaleDateString('ko-KR'),
          thumbnail: `data:${selectedImageMime};base64,${selectedImageBase64}`,
          analysis
        });
        // 브라우저 용량 보호를 위해 최근 10건 유지
        localStorage.setItem('archi_case_studies', JSON.stringify(saved.slice(0, 10)));
        renderCaseStudies();
        statusEl.textContent = '분석 완료! 아래 케이스 스터디 노트에 저장되었습니다.';
      } catch (err) {
        statusEl.textContent = '오류: ' + err.message;
      } finally {
        document.getElementById('visionBtn').disabled = false;
      }
    }

    function deleteCaseStudy(id) {
      const saved = JSON.parse(localStorage.getItem('archi_case_studies') || '[]').filter(c => c.id !== id);
      localStorage.setItem('archi_case_studies', JSON.stringify(saved));
      renderCaseStudies();
    }

    function renderCaseStudies() {
      const saved = JSON.parse(localStorage.getItem('archi_case_studies') || '[]');
      document.getElementById('caseCount').textContent = saved.length;
      const container = document.getElementById('caseStudyList');

      if (!saved.length) {
        container.innerHTML = `<div class="col-span-full bg-white p-8 rounded-2xl text-center text-slate-400 border border-dashed border-slate-300 text-sm">아직 분석한 케이스 스터디가 없습니다. 위에서 건축 사진이나 도면을 올려보세요.</div>`;
        return;
      }

      container.innerHTML = saved.map(item => `
        <div class="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden flex flex-col">
          <div class="h-48 bg-slate-100 relative">
            <img src="${item.thumbnail}" class="w-full h-full object-cover" />
            <button onclick="deleteCaseStudy(${item.id})" class="absolute top-2 right-2 bg-black/60 hover:bg-red-600 text-white text-xs px-2.5 py-1 rounded-lg">삭제</button>
          </div>
          <div class="p-5 space-y-2.5 text-sm flex-1">
            <div class="flex justify-between items-center">
              <h4 class="font-bold text-slate-900 text-base">${item.title}</h4>
              <span class="text-xs text-slate-400">${item.date}</span>
            </div>
            <p class="text-slate-700 font-medium">${item.analysis.summary}</p>
            <div class="text-xs space-y-1.5 text-slate-600 pt-2 border-t border-slate-100">
              <p><strong>• 매스/형태:</strong> ${item.analysis.mass_form}</p>
              <p><strong>• 파사드/재료:</strong> ${item.analysis.facade_material}</p>
              <p><strong>• 채광/공간감:</strong> ${item.analysis.light_space}</p>
              <p><strong>• 동선/배치:</strong> ${item.analysis.circulation}</p>
            </div>
            <div class="bg-amber-50 border border-amber-200 p-2.5 rounded-xl text-xs text-amber-900 mt-2">
              <strong>💡 설계 차용 아이디어:</strong> ${item.analysis.takeaway}
            </div>
          </div>
        </div>
      `).join('');
    }

    init();
  </script>
</body>
</html>
