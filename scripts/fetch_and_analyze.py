import os
import json
import feedparser
from datetime import datetime, timezone, timedelta
from google import genai
from google.genai import types

# 1. 수집할 국내외 건축 RSS 피드 목록
FEEDS = [
    {"name": "ArchDaily", "region": "해외", "url": "https://www.archdaily.com/rss"},
    {"name": "Dezeen", "region": "해외", "url": "https://www.dezeen.com/architecture/feed/"},
    {"name": "구글뉴스(국내건축)", "region": "국내", "url": "https://news.google.com/rss/search?q=%EA%B1%B4%EC%B6%95+%EC%84%A4%EA%B3%84+%ED%8A%B8%EB%A0%8C%EB%93%9C&hl=ko&gl=KR&ceid=KR:ko"},
]

def fetch_articles(limit_per_feed=8):
    articles = []
    for feed_info in FEEDS:
        try:
            parsed = feedparser.parse(feed_info["url"])
            for entry in parsed.entries[:limit_per_feed]:
                articles.append({
                    "title": entry.get("title", "").strip(),
                    "link": entry.get("link", "").strip(),
                    "published": entry.get("published", ""),
                    "source": feed_info["name"],
                    "region": feed_info["region"],
                    "raw_summary": entry.get("summary", "")[:300]
                })
        except Exception as e:
            print(f"[{feed_info['name']}] 수집 오류: {e}")
    return articles

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY 환경 변수가 설정되지 않았습니다.")

    client = genai.Client(api_key=api_key)
    raw_articles = fetch_articles()

    if not raw_articles:
        raise RuntimeError("수집된 기사가 없습니다.")

    # 2. 기사 번역, 요약 및 키워드 추출
    prompt_articles = f"""
다음은 국내외 건축 기사 목록입니다. 각 기사를 분석해 아래 JSON 배열 형식으로 반환하세요.
- 해외 기사는 제목을 자연스러운 한국어로 번역하세요.
- summary는 건축적 핵심 내용을 2문장 이내의 한국어로 요약하세요.
- keywords는 건축 트렌드 핵심 키워드 2~3개(한국어, '#' 제외)를 뽑으세요.

형식:
[
  {{
    "title_ko": "한국어 제목",
    "summary": "2문장 요약",
    "keywords": ["키워드1", "키워드2"],
    "source": "원본 source 유지",
    "region": "원본 region 유지",
    "published": "원본 published 유지",
    "link": "원본 link 유지"
  }}
]

기사 목록:
{json.dumps(raw_articles, ensure_ascii=False)}
"""
    res_articles = client.models.generate_content(
        model=model="gemini-3.5-flash-lite",,
        contents=prompt_articles,
        config=types.GenerateContentConfig(response_mime_type="application/json")
    )
    processed_articles = json.loads(res_articles.text)

    # 3. 미래 방향성 리포트 생성
    prompt_report = f"""
아래 최근 국내외 건축 기사 요약들을 종합해, 건축 미래 트렌드 리포트를 아래 JSON 형식으로 작성하세요.

형식:
{{
  "headline": "오늘의 건축 트렌드를 관통하는 한 줄 헤드라인",
  "outlook_short": "단기(1~2년) 전망 2문장",
  "outlook_mid": "중기(3~5년) 전망 2문장",
  "outlook_long": "장기(10년 후) 전망 2문장",
  "weak_signals": ["포착된 작은 변화 신호 1", "변화 신호 2", "변화 신호 3"],
  "global_vs_korea": "해외와 국내 건축 흐름 비교 2문장",
  "action_tip": "건축 설계자/학생을 위한 실전 인사이트 1~2문장"
}}

기사 데이터:
{json.dumps(processed_articles[:20], ensure_ascii=False)}
"""
    res_report = client.models.generate_content(
        model=model="gemini-3.5-flash-lite",,
        contents=prompt_report,
        config=types.GenerateContentConfig(response_mime_type="application/json")
    )
    future_report = json.loads(res_report.text)

    # 4. data/news_data.json 저장
    kst = timezone(timedelta(hours=9))
    updated_at = datetime.now(kst).strftime("%Y-%m-%d %H:%M KST")

    output = {
        "updated_at": updated_at,
        "future_report": future_report,
        "articles": processed_articles
    }

    os.makedirs("data", exist_ok=True)
    with open("data/news_data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"성공: 총 {len(processed_articles)}건의 기사와 미래 리포트를 저장했습니다.")

if __name__ == "__main__":
    main()
