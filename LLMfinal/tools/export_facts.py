"""src/soolxray_core.py의 근거 카드(FACTS)와 세율·연표를 data/ 폴더에 표로 내보냄 (코드와 데이터가 항상 같도록)"""
import os, sys, json, csv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, "src")
from soolxray_core import FACTS, TAX, SOJU_REF, SOJU_TIMELINE, BEER_TIMELINE, BEER_PRICE_EVENTS

json.dump(FACTS, open("data/fact_cards.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open("data/fact_cards.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id", "title", "text", "source", "date", "url"]); w.writeheader(); w.writerows(FACTS)
json.dump({"TAX": TAX, "SOJU_REF": SOJU_REF,
           "SOJU_TIMELINE": [dict(zip(["시작일", "출고가", "반출가격", "기준판매비율", "설명", "근거", "가정"], r)) for r in SOJU_TIMELINE],
           "BEER_TIMELINE": [dict(zip(["시작일", "리터당주세", "설명", "근거"], r)) for r in BEER_TIMELINE],
           "BEER_PRICE_EVENTS": [dict(zip(["날짜", "설명", "근거"], r)) for r in BEER_PRICE_EVENTS]},
          open("data/tax_rules_timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(FACTS), "fact cards exported")
