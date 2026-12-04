"""질문 분기와 근거 UI 회귀 테스트. CHAGEUN_TEST_LIVE=1이면 설정된 LLM도 호출합니다."""
import json
import os
import sys
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from server import Handler, ThreadingHTTPServer, parse


def test_answers(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.set_default_timeout(8000)
    page.goto(URL)
    page.get_by_role("button", name="장례식장은 어떻게 정하는지").click()
    requests = []
    response = {"status": "answered", "answer": "기도나 묵념으로 예를 표할 수 있어요.", "used": ["condolence"]}

    def reply(route):
        requests.append(route.request.post_data_json)
        route.fulfill(json=response)

    page.route("**/api/answer", reply)

    def ask(question):
        page.locator("#q").fill(question)
        page.locator("#q").press("Enter")
        return page.locator(".view:visible .surface").last

    question = "큰절을 하기 어려우면 어떻게 인사할까요?"
    card = ask(question)
    expect(card.locator(".aiAns")).to_have_text(response["answer"])
    expect(card.get_by_text("근거: 조문 순서와 절하는 횟수", exact=True)).to_be_visible()
    assert requests[0]["question"] == question
    assert {"condolence", "rights", "cremdoc"} <= {doc["id"] for doc in requests[0]["chunks"]}

    response.update(status="partial", answer="수의 소재는 확인할 수 있어요. 가격은 장례식장에 확인해 주세요.", used=["shroud"])
    card = ask("수의는 꼭 삼베로 해야 해요? 서울에서 얼마예요?")
    expect(card.get_by_text("확인할 수 있는 부분")).to_be_visible()
    expect(card.get_by_text("삼베 수의", exact=True)).to_be_visible()
    expect(card.get_by_text("평소 입던 옷", exact=True)).to_be_visible()
    assert requests[-1]["previousQuestion"] == question

    response.update(status="answered", answer="예전에는 삼베 상복을 입었고 요즘에는 검은 양복을 입기도 해요.", used=["mourningdress"])
    card = ask("상주 옷은 전통이랑 요즘이랑 어떻게 달라요?")
    expect(card.get_by_text("전통 삼베 상복", exact=True)).to_be_visible()
    expect(card.get_by_text("남성 상복 예시", exact=True)).to_be_visible()
    expect(card.get_by_text("여성 상복 예시", exact=True)).to_be_visible()
    expect(card.locator(".answer-illustration")).to_have_count(1)

    response.update(status="unknown", answer="와이파이 비밀번호는 해당 장례식장에 확인해 주세요.", used=[])
    card = ask("수원병원 장례식장 와이파이 비밀번호 알려줘")
    expect(card.locator(".aiAns")).to_have_text(response["answer"])
    expect(card.locator(".answer-illustration")).to_have_count(0)
    expect(card.get_by_text("근거: 조문 순서와 절하는 횟수", exact=True)).to_have_count(0)

    response.update(status="clarify", answer="어떤 서류를 말씀하시는 건가요?", used=[])
    expect(ask("그건 어디에 내요?").locator(".aiAns")).to_have_text(response["answer"])

    response.update(status="unknown", answer="내장 자료에는 주소가 없어요.", web={
        "answer": "공식 시설 안내에서 위치를 확인했어요.",
        "sources": [{"title": "시설 공식 안내", "url": "https://www.sisul.or.kr/"}],
    })
    card = ask("서울시립승화원 도로명주소가 뭐야?")
    expect(card.locator(".web-answer")).to_have_text(response["web"]["answer"])
    expect(card.get_by_role("link", name="시설 공식 안내")).to_have_attribute("href", "https://www.sisul.or.kr/")

    count = len(requests)
    expect(ask("관 가격").get_by_role("button", name="미리 알고 가기에서 보기")).to_be_visible()
    assert len(requests) == count

    page.unroute("**/api/answer", reply)
    page.route("**/api/answer", lambda route: route.fulfill(status=503, json={"error": "offline"}))
    card = ask("수원병원 장례식장 와이파이 비밀번호 알려줘")
    expect(card.get_by_text("답변 연결 오류")).to_be_visible()
    expect(card.get_by_role("button", name="다시 물어보기")).to_be_visible()
    assert not errors, errors

    if os.environ.get("CHAGEUN_TEST_LIVE") == "1":
        page.unroute("**/api/answer")
        for question, expected in [
            ("절을 하지 않는 종교라면 영정 앞에서 어떻게 예를 표해요?", {"answered", "partial"}),
            ("수원병원 장례식장 와이파이 비밀번호 알려줘", {"unknown"}),
        ]:
            with page.expect_response("**/api/answer", timeout=67000) as pending:
                card = ask(question)
            result = pending.value.json()
            assert pending.value.ok and result["status"] in expected, result
            expect(card.locator(".aiAns")).to_have_text(result["answer"])
            print(result["status"], result["answer"], result["used"])
        with page.expect_response("**/api/answer", timeout=67000) as pending:
            card = ask("서울시립승화원 도로명주소가 뭐야?")
        result = pending.value.json()
        assert pending.value.ok, result
        if result.get("web", {}).get("sources"):
            expect(card.locator(".web-answer")).to_be_visible()
            print("Google Search", [s["title"] for s in result["web"]["sources"]])
        else:
            assert result.get("searchUrl") and os.environ.get("CHAGEUN_REQUIRE_WEB") != "1", result
            expect(card.get_by_role("link", name="공개 자료 직접 검색하기")).to_be_visible()
            print("자동 검색 출처 미수신 · 직접 검색 연결 확인")


if __name__ == "__main__":
    try:
        parse(json.dumps({"status": "answered", "answer": "근거가 없는 답", "used": ["invalid"]}), {"valid"})
    except ValueError:
        pass
    else:
        raise AssertionError("출처가 없는 답변이 통과했어요")

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        URL = f"http://127.0.0.1:{server.server_port}/"
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                test_answers(browser.new_page(viewport={"width": 390, "height": 844}))
        finally:
            server.shutdown()
    print("질문·근거·오류 화면 통과")
