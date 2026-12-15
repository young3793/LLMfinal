"""1차 검증: 계산 결과를 공식 발표·보도 수치와 대조 (LLM 없이 실행 가능)"""
import os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src")); os.chdir(ROOT)   # 저장소 루트 기준 경로
from soolxray_core import *

ok = lambda name, got, want, tol: print(f"[{'PASS' if abs(got-want)<=tol else 'FAIL'}] {name}: 계산 {got:.2f} / 기준 {want} (허용 ±{tol})") or abs(got-want)<=tol
R = []

# --- 소주: 국세청 발표 (F03) ---
f0 = soju_factory(586, 0.0)
R.append(ok("참이슬 세금(기준판매비율 전)", f0["주세"]+f0["교육세"]+f0["출고부가세"], 661, 1.5))
R.append(ok("참이슬 출고가(기준판매비율 전)", f0["출고가"], 1247, 1.5))
f22 = soju_factory(586, 0.22)
R.append(ok("과세표준(22%)", f22["과세표준"], 457, 0.5))
R.append(ok("참이슬 출고가(22%)", f22["출고가"], 1115, 1.0))
R.append(ok("인하액", f0["출고가"]-f22["출고가"], 132, 1.0))
R.append(ok("인하율 %", (1-f22["출고가"]/f0["출고가"])*100, 10.6, 0.05))
# --- 소주: 택스워치 예시 (F06) 반출 546.3원 ---
t = soju_factory(546.3, 0.0)
R.append(ok("택스워치 주세", t["주세"], 393.3, 0.1))
R.append(ok("택스워치 교육세", t["교육세"], 118, 0.1))
R.append(ok("택스워치 부가세", t["출고부가세"], 105.8, 0.1))
R.append(ok("택스워치 출고가", t["출고가"], 1163.4, 0.1))
# --- 맥주: 택스워치 예시 (F06) 500ml ---
b = beer_tax(500)
R.append(ok("맥주 500ml 주세", b["주세"], 442.85, 0.01))
R.append(ok("맥주 500ml 교육세", b["교육세"], 132.85, 0.01))
# --- 생맥주 경감 종료 시 증가분: 세계일보 (F10) 88.6원 ---
R.append(ok("생맥주 500ml 주세 증가분", beer_tax(500)["주세"]-beer_tax(500, True)["주세"], 88.6, 0.05))
# --- 메뉴가 분해 합계가 메뉴가와 같아야 함 ---
a = anatomize("소주", menu_price=5000, year="2024")
R.append(ok("분해 합계 = 메뉴가", sum(a["메뉴판"]["구성"].values()), 5000, 1e-6))

# --- KOSIS 데이터: KOSIS 원본 계산값과 대조 ---
df = load_kosis(KOSIS_CSV)
print("항목:", list(df.columns))
assert "막걸리" not in df.columns
c = cpi_compare(df, ["소주", "맥주"], 2021, 2024)
print(json.dumps(c, ensure_ascii=False))
c20 = cpi_compare(df, ["소주", "맥주"], 2020, 2024)
R.append(ok("2020→2024 전체 (+14.18%)", c20["기준_전체물가"]["상승률%"], 14.18, 0.01))
R.append(ok("2020→2024 소주 (+8.52%)", c20["항목별"][0]["상승률%"], 8.52, 0.01))
R.append(ok("2020→2024 맥주 (+12.42%)", c20["항목별"][1]["상승률%"], 12.42, 0.01))
R.append(ok("소주 %p (-5.66)", c20["항목별"][0]["전체대비%p"], -5.66, 0.01))
R.append(ok("맥주 %p (-1.76)", c20["항목별"][1]["전체대비%p"], -1.76, 0.01))
for it, want in [("2021 총지수 YoY", 2.5), ("2022 총지수 YoY", 5.1), ("2023 총지수 YoY", 3.6), ("2024 총지수 YoY", 2.3)]:
    R.append(ok(it, cpi_yoy(df, "전체", int(it[:4]))["상승률%"], want, 0.05))
for it, want in [("소주", [0.6, 7.6, 2.6, -2.3]), ("맥주", [0.2, 5.5, 2.4, 3.9])]:
    for y, w in zip(range(2021, 2025), want):
        R.append(ok(f"{y} {it} YoY", cpi_yoy(df, it, y)["상승률%"], w, 0.05))
print(json.dumps(cpi_change(df, "주류", 2020, 2024), ensure_ascii=False))
print(cpi_plot(df, ["주류", "소주", "맥주"], 2015, 2024, path="results/cpi_plot.png"))

# --- RAG ---
ret = FactRetriever(FACTS)
for q, want in [("기준판매비율이 뭐야", {"F01", "F02"}), ("맥주 세금은 어떻게 매겨?", {"F05", "F06", "F08", "F09", "F10"}),
                ("생맥주 세금 오르나요", {"F10"}), ("참이슬 출고가 구성", {"F03", "F04"})]:
    top = [f["id"] for f in ret.search(q, 3)]
    hit = bool(set(top) & want)
    print(f"[{'PASS' if hit else 'FAIL'}] RAG '{q}' → {top}"); R.append(hit)

# --- 근거 카드 선택: LLM이 목록에 없는 id나 깨진 JSON을 내면 규칙으로 대체 ---
fs = facts_for("price_change", price_change("소주", 6000, 7000, "2023-06", "2026-11"))
c1 = pick_card(lambda p: '{"card": "F14"}', "q", "s", fs); c2 = pick_card(lambda p: '{"card": "F13"}', "q", "s", fs)
c3 = pick_card(lambda p: "카드는 F14입니다", "q", "s", fs)
print("카드 선택:", c1, c2, c3); R.append(c1 == ("F14", "LLM") and c2[1] == c3[1] == "규칙(예비)" and c2[0] == fs[0]["id"])

# --- 규칙 라우터 ---
for q, tool in [("2020년부터 2024년까지 소주 물가 얼마나 올랐어?", "cpi_change"),
                ("2021~2024년 소주랑 맥주가 전체 물가보다 덜 올랐어?", "cpi_compare"),
                ("2022년 맥주 물가 전년 대비?", "cpi_yoy"),
                ("식당 소주 6,000원이면 세금 얼마야", "anatomize"),
                ("주류 2010~2024 그래프 그려줘", "cpi_plot"),
                ("교육세는 왜 붙어?", "search_facts")]:
    got = rule_router(q)["tool"]; print(f"[{'PASS' if got==tool else 'FAIL'}] 라우터 '{q}' → {got}"); R.append(got == tool)

# --- 메뉴 JSON 파싱 (VLM 출력 형식 테스트용 문자열) ---
vlm_like = '```json\n[{"name":"참이슬","type":"소주","volume_ml":null,"draft":false,"price":"5,000원"},{"name":"카스 생맥주 500cc","type":"맥주","volume_ml":"500","draft":null,"price":4500},{"name":"콜라","type":"기타","price":2000}]\n```'
items = parse_menu(vlm_like); print(items)
R.append(items[0]["price"] == 5000 and items[1]["draft"] and items[1]["volume_ml"] == 500)
print(json.dumps(anatomize_menu(items), ensure_ascii=False, default=str)[:600])

# --- 에이전트 (LLM 없이: 규칙 라우터 + 코드 요약 답변) ---
ag = SoolAgent(df, ret, llm=None)
for q in ["2021~2024년 소주랑 맥주가 전체 물가보다 덜 올랐어?", "식당에서 소주 6000원이면 세금이 얼마야?"]:
    print(ag.ask(q)["답변"])
# 가짜 LLM: 도구를 고르고 근거 카드를 골라도 화면의 숫자는 코드가 쓴 것만
fake = lambda p: ('{"tool": "price_change", "args": {"kind": "소주", "old_price": 6000, "new_price": 7000, "old_date": "2023-06", "new_date": "2026-11"}}'
                  if "도구 하나를 골라" in p else '{"card": "F14"} 소주는 50% 올랐습니다.')
out = SoolAgent(df, ret, llm=fake).ask("2023년 6월 소주 6000원이 지금 7000원, 왜?")
print(out["선택방식"], out["근거선택"], out["답변"])
R.append(out["선택방식"] == out["근거선택"] == "LLM" and out["고른근거"] == "F14" and "50%" not in out["답변"] and "+962원" in out["답변"])
print(f"\n총 {len(R)}개 중 {sum(R)}개 통과")

# --- 해부 설명 + 그래프 ---
a = anatomize_menu(items)[0]
print(explain_anatomy(a)["답변"])
e1 = explain_anatomy(a, lambda p: '{"card": "F11"}'); e2 = explain_anatomy(a, lambda p: "공장 출고가 1,108원이 한 병 값입니다")
print(e1["답변"]); print(e2["답변"])
assert e1["고른근거"] == "F11" and e2["근거선택"] == "규칙(예비)" and e1["요약"] == e2["요약"] == a["메뉴판"]["요약"] and "1,108원이 한 병" not in e2["답변"]
print(plot_breakdown(a, "results/breakdown_example.png"))
print("해부 설명/검증 PASS")

# --- 가격 변화 해부 ---
pc = price_change("소주", 6000, 7000, "2023-06", "2026-11")
print(json.dumps(pc, ensure_ascii=False, default=str)[:900])
R.append(ok("1,166원 역산 출고가 재현", soju_factory(pc["이전"]["공장단계"]["반출가격"], 0)["출고가"], 1166, 0.01))
R.append(ok("구성 합계 = 가격 차이", sum(pc["구성"].values()), 1000, 1e-6))
R.append(ok("소주 세금제도 변화(2023.6→2026.11)", pc["구성"]["세금 제도 변화(주세+교육세)"], -91.24, 0.01))
R.append(len(pc["사이에있었던일"]) == 3)
pb = price_change("맥주", 5000, 5000, "2026-06", "2027-03", volume_ml=500, draft=True)
R.append(ok("생맥주 경감 종료 주세+교육세 증가 (보도: 88.6 / 약 115)", pb["구성"]["세금 제도 변화(주세+교육세)"], 115.1, 0.05))
pb2 = price_change("맥주", 4000, 4500, "2022-02", "2023-05")
R.append(ok("맥주 834.4→885.7 500ml 주세 증가", pb2["이후" if False else "현재"]["공장단계"]["주세"] - pb2["이전"]["공장단계"]["주세"], 25.65, 0.01))
print(price_change("소주", 5000, 6000, None)["오류"], "/", price_change("소주", 4000, 5000, "2020")["오류"])
rr = rule_router("2023년 6월엔 소주 6,000원이었는데 지금 7,000원이야 왜?"); print(rr); R.append(rr["tool"] == "price_change" and rr["args"]["old_date"] == "2023-6")
ag2 = SoolAgent(df, ret)
print(ag2.ask("2023년 6월엔 소주 6,000원이었는데 지금 7,000원이야 왜?")["답변"])
# --- 요약 줄: AI가 결론을 뒤집지 않도록 계산 결과에 넣는 문장 ---
sm = price_change("소주", 6000, 7000, "2023-06", "2026-11")["요약"]; print(sm)
R.append("(거의 그대로)" in sm and "유통·가게 쪽 변화 +962원" in sm and "2023-06" in sm and "-15" not in sm)
sa = anatomize("소주", menu_price=7000)["메뉴판"]["요약"]; print(sa)
R.append("1,058원(15.1%)" in sa and "유통·가게 몫 5,356원" in sa)
# --- AI에게 주는 근거 카드: 그 기간에 있었던 일만 (2022년 2월 인상 카드 F13이 섞이지 않게) ---
fids = [f["id"] for f in facts_for("price_change", price_change("소주", 6000, 7000, "2023-06", "2026-11"))]
print("가격 변화 설명용 카드:", fids); R.append("F13" not in fids and {"F01", "F02", "F04"} <= set(fids))
# --- 영어 요약도 코드가 씀: 세금 제도 변화 -91원, 세금 합계 0원 ---
en = fact_summary("price_change", price_change("소주", 6000, 7000, "2023-06", "2026-11"), "en"); print(en)
R.append("Tax-rule change -91 won" in en and "total tax changed by 0 won (almost unchanged)" in en and "+962 won" in en)
print(f"\n최종 {len(R)}개 중 {sum(R)}개 통과")
