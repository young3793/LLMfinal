"""2차 검증: soolxray_core를 쓰지 않고, 표준 라이브러리(csv, Decimal)만으로 다시 계산해 대조"""
import csv, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
from decimal import Decimal as D, ROUND_HALF_UP

# KOSIS 원본을 csv 모듈로 직접 읽기
rows = {}
with open("data/kosis_cpi_purpose_national_1990-2024.csv", encoding="utf-8-sig") as f:
    r = csv.reader(f); head = next(r)
    for line in r:
        name = line[1].replace("　", "").strip()
        rows.setdefault(name, line)
def ymean(name, y):
    idx = [i for i, h in enumerate(head) if h.startswith(f"{y}.")]
    vals = [D(rows[name][i]) for i in idx]
    return sum(vals) / len(vals)
def chg(name, a, b):
    return ((ymean(name, b) / ymean(name, a) - 1) * 100).quantize(D("0.01"), ROUND_HALF_UP)

checks = {
    "전체 2020→2024": chg("0 총지수", 2020, 2024),
    "소주 2020→2024": chg("소주", 2020, 2024),
    "맥주 2020→2024": chg("맥주", 2020, 2024),
    "주류 2020→2024": chg("02.1 주류", 2020, 2024),
    "전체 2021→2024": chg("0 총지수", 2021, 2024),
    "소주 2021→2024": chg("소주", 2021, 2024),
    "맥주 2021→2024": chg("맥주", 2021, 2024),
    "소주 2022 YoY": chg("소주", 2021, 2022),
    "맥주 2024 YoY": chg("맥주", 2023, 2024),
}
# 세금 — Decimal로 다시
def soju(rp, ratio):
    rp, ratio = D(str(rp)), D(str(ratio))
    base = rp * (1 - ratio); lt = base * D("0.72"); ed = lt * D("0.3"); vat = (rp + lt + ed) * D("0.1")
    return {"과세표준": base, "주세": lt, "교육세": ed, "부가세": vat, "출고가": rp + lt + ed + vat}
s0, s22, s232 = soju(586, 0), soju(586, "0.22"), soju(586, "0.232")
menu = D(6000); vat_all = menu * D(10) / D(110)
checks.update({
    "출고가(비율 0)": s0["출고가"].quantize(D("0.01")), "출고가(22%)": s22["출고가"].quantize(D("0.01")),
    "출고가(23.2%)": s232["출고가"].quantize(D("0.01")),
    "6000원 소주 세금합(2026)": (s232["주세"] + s232["교육세"] + vat_all).quantize(D("0.01")),
    "6000원 소주 가게몫(2026)": (menu - vat_all - D(586) - s232["주세"] - s232["교육세"]).quantize(D("0.01")),
    "맥주 500ml 주세": (D("885.7") * D("0.5")).quantize(D("0.01")),
    "생맥주 500ml 주세": (D("885.7") * D("0.8") * D("0.5")).quantize(D("0.01")),
})
# 가격 변화: 1,166원 시기 반출가격 역산 → 2026 시나리오와 세금 차이
rp_old = D(1166) / D("1.1") / (1 + D("0.72") * D("1.3"))
tax_old = rp_old * D("0.72") * D("1.3"); tax_new = s232["주세"] + s232["교육세"]
checks["소주 세금제도 변화 2023.6→2026"] = (tax_new - tax_old).quantize(D("0.01"))
checks["소주 반출가격 변화 2023.6→2026"] = (D(586) - rp_old).quantize(D("0.01"))
checks["생맥주 경감종료 주세+교육세 증가"] = (D("885.7") * D("0.2") * D("0.5") * D("1.3")).quantize(D("0.01"))
print(json.dumps({k: str(v) for k, v in checks.items()}, ensure_ascii=False, indent=1))

# 1차(코어) 결과와 비교
sys.path.insert(0, "src"); import warnings; warnings.filterwarnings("ignore")
from soolxray_core import *
df = load_kosis(KOSIS_CSV)
core = {
    "전체 2020→2024": cpi_change(df, "전체", 2020, 2024)["상승률%"], "소주 2020→2024": cpi_change(df, "소주", 2020, 2024)["상승률%"],
    "맥주 2020→2024": cpi_change(df, "맥주", 2020, 2024)["상승률%"], "주류 2020→2024": cpi_change(df, "주류", 2020, 2024)["상승률%"],
    "전체 2021→2024": cpi_change(df, "전체", 2021, 2024)["상승률%"], "소주 2021→2024": cpi_change(df, "소주", 2021, 2024)["상승률%"],
    "맥주 2021→2024": cpi_change(df, "맥주", 2021, 2024)["상승률%"], "소주 2022 YoY": cpi_yoy(df, "소주", 2022)["상승률%"],
    "맥주 2024 YoY": cpi_yoy(df, "맥주", 2024)["상승률%"],
    "출고가(비율 0)": soju_factory(586, 0)["출고가"], "출고가(22%)": soju_factory(586, .22)["출고가"],
    "출고가(23.2%)": soju_factory(586, .232)["출고가"],
    "6000원 소주 세금합(2026)": anatomize("소주", 6000)["메뉴판"]["세금합계"],
    "6000원 소주 가게몫(2026)": anatomize("소주", 6000)["메뉴판"]["구성"]["유통·가게 몫"],
    "맥주 500ml 주세": beer_tax(500)["주세"], "생맥주 500ml 주세": beer_tax(500, True)["주세"],
    "소주 세금제도 변화 2023.6→2026": price_change("소주", 6000, 7000, "2023-06", "2026-11")["구성"]["세금 제도 변화(주세+교육세)"],
    "소주 반출가격 변화 2023.6→2026": price_change("소주", 6000, 7000, "2023-06", "2026-11")["구성"]["제조사 반출가격 변화"],
    "생맥주 경감종료 주세+교육세 증가": price_change("맥주", 5000, 5000, "2026-06", "2027-03", 500, True)["구성"]["세금 제도 변화(주세+교육세)"],
}
bad = [k for k in checks if abs(float(checks[k]) - float(core[k])) > 0.006]
print("불일치:", bad or "없음", f"({len(checks)}개 항목)")
