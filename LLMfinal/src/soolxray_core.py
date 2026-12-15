# %% [facts]
# ============================================================
# ① 근거 카드 (RAG 지식베이스) — 공식 자료·보도만, 출처·날짜 포함
#    숫자는 전부 아래 카드나 KOSIS 원본 CSV에서만 나옵니다.
# ============================================================
FACTS = [
    {"id": "F01", "title": "기준판매비율 도입 (2024.1.1)",
     "text": "기준판매비율은 국산 종가세 주류의 주세를 계산할 때 과세표준(세금 매기는 기준 금액)에서 빼 주는 비율이다. "
             "국세청은 2023년 12월 소주 기준판매비율을 22.0%로 정했고 2024년 1월 1일 출고분부터 적용했다. 비율이 클수록 세금이 줄어든다.",
     "source": "쿠키뉴스", "date": "2023-12-17",
     "url": "https://www.kukinews.com/article/view/kuk202312170052"},
    {"id": "F02", "title": "소주 기준판매비율 23.2% (국세청 고시 제2026-23호)",
     "text": "국세청 고시 제2026-23호(2026.7.1.)의 증류주류 기준판매비율은 소주 23.2%, 위스키 28.0%, 브랜디 11.2%, 일반 증류주 21.3%, 리큐르 22.7%이다. "
             "소주 23.2%는 고시 제2025-29호로 2026년 1월 1일부터 시행되었다.",
     "source": "국세청 고시", "date": "2026-07-01",
     "url": "https://nts.go.kr/nts/na/ntt/selectNttInfo.do?nttSn=1352936"},
    {"id": "F03", "title": "참이슬 출고가 구성 1,247원 = 반출가격 586원 + 세금 661원",
     "text": "하이트진로 참이슬 출고가격은 1,247원(반출가격 586원 + 세금 661원)이다. 기준판매비율 22%를 적용하면 과세표준이 586원에서 457원으로 낮아지고, "
             "출고가는 132원(10.6%) 낮은 1,115원이 된다.",
     "source": "쿠키뉴스(국세청 발표 인용)", "date": "2023-12-17",
     "url": "https://www.kukinews.com/article/view/kuk202312170052"},
    {"id": "F04", "title": "2023년 11월 소주 출고가 인상",
     "text": "하이트진로는 2023년 11월 소주 출고가를 1,166원에서 1,247원으로 81원 올렸다. 이후 기준판매비율 적용으로 132원을 내려 1,115원이 되었다.",
     "source": "아주경제", "date": "2023-12-19",
     "url": "https://www.ajunews.com/view/20231219155501503"},
    {"id": "F05", "title": "주세법 제8조 세율",
     "text": "주세법 제8조: 증류주류(소주 등) 세율은 100분의 72(72%)이고, 맥주는 1킬로리터당 885,700원(1리터당 885.7원)이다. "
             "맥주는 술값이 아니라 양에 세금을 매기는 종량세, 소주는 가격에 비율로 매기는 종가세다.",
     "source": "국가법령정보센터 주세법", "date": "2026-11-28 확인",
     "url": "https://www.law.go.kr/법령/주세법"},
    {"id": "F06", "title": "교육세 = 주세의 30% (소주·맥주)",
     "text": "소주와 맥주에는 주세의 30%가 교육세로 붙는다. 예: 참이슬 후레쉬 출고가 1,163.4원 = 반출 546.3원 + 주세 393.3원(72%) + 교육세 118원(주세의 30%) + 부가세 105.8원. "
             "맥주 500ml는 주세 442.85원, 교육세 132.85원이다.",
     "source": "택스워치", "date": "2023-04-11",
     "url": "https://www.taxwatch.co.kr/article/tax/2023/04/11/0003"},
    {"id": "F07", "title": "부가가치세 10%",
     "text": "부가가치세 세율은 10%다. 출고 단계 부가세는 (반출가격+주세+교육세)의 10%이며, 여러 단계를 거쳐도 최종 소비자가 부담하는 부가세 합계는 최종 가격의 10/110이다(일반과세자 기준).",
     "source": "국가법령정보센터 부가가치세법 제30조", "date": "2026-11-28 확인",
     "url": "https://www.law.go.kr/법령/부가가치세법"},
    {"id": "F08", "title": "맥주 종량세 전환과 물가연동",
     "text": "맥주와 탁주는 2020년 종량세로 바뀌었고 2021년부터 물가에 맞춰 세율을 조정했다. 기존 종가세에서는 주세 72%에 교육세 30%, 부가세까지 붙어 출고원가의 약 113%가 세금이었다.",
     "source": "택스워치", "date": "2023-08-07",
     "url": "https://www.taxwatch.co.kr/article/tax/2023/08/07/0002"},
    {"id": "F09", "title": "맥주 주세 인상 (2022·2023년 4월)",
     "text": "2023년 4월부터 맥주 주세가 1리터당 855.2원에서 885.7원으로 30.5원 올랐다. 정부는 그 전 해(2022년)에도 1리터당 20.8원을 올렸다. 2023년까지는 물가에 맞춰 매년 4월 1일 세율을 바꿨고, 2023년 세법개정안에서 이 물가연동 방식을 폐지하기로 했다.",
     "source": "뉴시스·뉴스토마토", "date": "2023-02-20",
     "url": "https://www.newsis.com/view/NISX20230220_0002198745"},
    {"id": "F10", "title": "생맥주 주세 20% 경감과 종료 논의",
     "text": "생맥주(추출장치를 쓰는 8L 이상 용기)는 2020년 종량세 전환 때부터 맥주 세율의 80%만 낸다. 현행법상 2026년 12월 31일 반출분까지 적용된다. "
             "정부의 2026년 세제개편안은 연장하지 않기로 했고, 그대로 끝나면 500㎖ 기준 주세 88.6원, 교육세·부가세를 더한 세 부담은 약 127원 늘어난다. 국회에는 경감을 계속하자는 개정안도 발의되어 있다.",
     "source": "세계일보·이코노미스트", "date": "2026-08-17",
     "url": "https://www.segye.com/newsView/20260804520525"},
    {"id": "F11", "title": "식당 소주값은 출고가 인하에도 잘 안 내려감",
     "text": "출고가 인하는 대형마트·편의점 등 가정 채널에는 며칠 뒤 반영되지만, 식당·술집 등 유흥 채널은 가격 변동이 쉽지 않다는 전망이 나왔다. "
             "당시 음식점 소주는 한 병에 7,000~8,000원까지 오른 상태였다.",
     "source": "비즈워치·서울신문", "date": "2023-12-21",
     "url": "https://news.bizwatch.co.kr/article/consumer/2023/12/21/0007"},
    {"id": "F12", "title": "소비자물가지수(CPI)",
     "text": "소비자물가지수(CPI)는 가구가 사는 상품·서비스 가격의 변동을 기준연도(2020년=100) 대비 지수로 나타낸 통계다. "
             "이 서비스는 KOSIS 「소비자물가지수(2020=100) 지출목적별」(DT_1J22001) 전국 월별 자료 1990.01~2024.12를 쓴다.",
     "source": "KOSIS 국가통계포털(통계청)", "date": "2026-11 다운로드",
     "url": "https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1J22001"},
    {"id": "F13", "title": "2022년 2월 소주 출고가 인상",
     "text": "하이트진로는 2022년 2월 23일부터 참이슬 후레쉬·오리지널 360ml 출고가를 7.9% 올렸다. 주정 등 원부자재 값, 물류비, 공병 취급수수료가 올랐다는 이유였다. 세율 변화가 아닌 원가 때문이었다.",
     "source": "아시아경제", "date": "2022-02-18",
     "url": "https://view.asiae.co.kr/article/2022021810392360769"},
    {"id": "F14", "title": "출고가가 조금 오르면 식당은 1,000원 올린다",
     "text": "소주 출고가가 70~80원 오르면 식당은 인건비·식자재 인상분까지 더해 병당 1,000원씩 올리는 경우가 많았다. 2022년 출고가 인상 때 식당 소주는 4,000~5,000원에서 5,000~6,000원으로 뛰었다.",
     "source": "뉴시스", "date": "2023-10-31",
     "url": "https://mobile.newsis.com/view/NISX20231011_0002479167"},
    {"id": "F15", "title": "하이트진로 맥주 출고가 인상 (2023·2025년)",
     "text": "하이트진로는 2023년 11월 9일 테라·켈리 등 맥주 출고가를 평균 6.8%, 2025년 5월 28일 평균 2.7% 올렸다. 2025년 인상 이유는 원부자재 가격 상승이었다.",
     "source": "서울신문·SBS Biz", "date": "2025-05-13",
     "url": "https://biz.sbs.co.kr/amp/article/20000234193"},
    {"id": "F16", "title": "세금이 줄 때 반출가격을 올린 경우 (처음처럼)",
     "text": "롯데칠성음료는 2024년 1월 기준판매비율 적용과 동시에 처음처럼(360ml) 반출가격을 6.8%, 새로를 8.9% 올렸다. 그래서 출고가는 처음처럼 4.5%, 새로 2.7%만 내려갔다. 브랜드마다 출고가 변화가 다르다.",
     "source": "이코노미스트", "date": "2023-12-18",
     "url": "https://economist.co.kr/article/view/ecn202312180040"},
]

# %% [tax]
# ============================================================
# ② 술값 해부 계산기 — 숫자는 LLM이 아니라 이 함수가 계산
# ============================================================
TAX = {
    "soju_rate": 0.72,              # 주세법 제8조 (F05)
    "edu_rate": 0.30,               # 교육세 = 주세의 30% (F06)
    "vat_rate": 0.10,               # 부가가치세법 제30조 (F07)
    "beer_won_per_l": 885.7,        # 주세법 제8조 (F05)
    "draft_beer_factor": 0.80,      # 생맥주 80% (2026.12.31까지, F10)
    "soju_ratio": {"2023": 0.0, "2024": 0.22, "2026": 0.232},   # 기준판매비율 (F01, F02)
}
# 공개된 반출가격: 참이슬 후레쉬 360ml, 2023.12 국세청 발표 기준 (F03)
SOJU_REF = {"name": "참이슬 후레쉬 360ml", "release_price": 586, "as_of": "2023-12", "fact": "F03"}


def soju_factory(release_price, ratio):
    """종가세: 반출가격 → 출고가 구성."""
    base = release_price * (1 - ratio)                  # 과세표준
    liquor = base * TAX["soju_rate"]                    # 주세 72%
    edu = liquor * TAX["edu_rate"]                      # 교육세
    vat = (release_price + liquor + edu) * TAX["vat_rate"]
    return {"반출가격": release_price, "기준판매비율": ratio, "과세표준": base,
            "주세": liquor, "교육세": edu, "출고부가세": vat,
            "출고가": release_price + liquor + edu + vat}


def beer_tax(volume_ml, draft=False):
    """종량세: 양만 알면 주세·교육세가 정해짐 (출고가와 무관)."""
    rate = TAX["beer_won_per_l"] * (TAX["draft_beer_factor"] if draft else 1.0)
    liquor = volume_ml / 1000 * rate
    return {"용량ml": volume_ml, "생맥주": draft, "리터당주세": rate,
            "주세": liquor, "교육세": liquor * TAX["edu_rate"]}


def split_menu_price(menu_price, liquor, edu, maker=None):
    """메뉴판 가격을 세금 / 제조사 / 유통·가게 몫으로 나눔.
    부가세 합계 = 메뉴가 × 10/110 (일반과세자 가정, F07)."""
    vat_total = menu_price * TAX["vat_rate"] / (1 + TAX["vat_rate"])
    parts = {"주세": liquor, "교육세": edu, "부가세(전 단계 합계)": vat_total}
    rest = menu_price - liquor - edu - vat_total
    if maker is not None:
        parts["제조사 몫(반출가격)"] = maker
        rest -= maker
        parts["유통·가게 몫"] = rest
    else:
        parts["제조사+유통+가게 몫(공식 분리 자료 없음)"] = rest
    tax_sum = liquor + edu + vat_total
    big = max(parts, key=lambda k: parts[k])
    summary = (f"메뉴판 가격 {menu_price:,}원 중 세금(주세·교육세·부가세)은 {tax_sum:,.0f}원({tax_sum / menu_price * 100:.1f}%)이고, "
               f"가장 큰 몫은 {big} {parts[big]:,.0f}원이다. 공장 출고가는 메뉴판 가격이 아니다.")
    return {"요약": summary, "메뉴가": menu_price, "구성": parts, "세금합계": tax_sum,
            "세금비중%": tax_sum / menu_price * 100, "경고": rest < 0}


def anatomize(kind, menu_price=None, volume_ml=None, draft=False, year="2026",
              release_price=None):
    """kind: '소주' | '맥주'. 반환값은 모두 계산 결과 + 사용한 가정."""
    if kind == "소주":
        rp = release_price if release_price is not None else SOJU_REF["release_price"]
        ratio = TAX["soju_ratio"][year]
        f = soju_factory(rp, ratio)
        out = {"종류": "소주(종가세)", "공장단계": f,
               "가정": [f"반출가격 {rp}원 = {SOJU_REF['name']} {SOJU_REF['as_of']} 공개치"
                       if release_price is None else f"반출가격 {rp}원 = 사용자 입력",
                       f"기준판매비율 {ratio*100:.1f}% ({year}년 적용)"],
               "근거": ["F02" if year == "2026" else "F01", "F03", "F05", "F06", "F07"]}
        if year == "2026" and release_price is None:
            out["가정"].append("2023.12 이후 반출가격이 그대로라고 가정한 시나리오")
        if menu_price:
            out["메뉴판"] = split_menu_price(menu_price, f["주세"], f["교육세"], maker=rp)
        return out
    if kind == "맥주":
        vol = volume_ml or 500
        t = beer_tax(vol, draft)
        out = {"종류": "맥주(종량세)", "공장단계": t,
               "가정": [f"용량 {vol}ml" + (" (메뉴판 기준)" if volume_ml else " (표기 없어 500ml로 가정)"),
                       "맥주 출고가는 공식 공개치가 없어 제조사·유통·가게 몫은 합쳐서 표시"],
               "근거": ["F05", "F06", "F07"] + (["F10"] if draft else [])}
        if menu_price:
            out["메뉴판"] = split_menu_price(menu_price, t["주세"], t["교육세"])
        return out
    raise ValueError("소주 또는 맥주만 해부할 수 있습니다")

# %% [change]
# ============================================================
# ②-2 가격 변화 해부 — "지난번이랑 왜 달라?"
#     날짜별 세율·출고가 연표(근거 카드)로 두 시점의 세금 차이를 계산
# ============================================================
# 참이슬 후레쉬 360ml 공장 단계 (근거: F03·F04·F13·F01·F02)
SOJU_TIMELINE = [  # (시작일, 출고가 또는 None, 반출가격, 기준판매비율, 설명, 근거, 가정여부)
    ("2022-02-23", 1166, None, 0.0,  "출고가 7.9% 인상 → 1,166원 (원부자재 원가)", ["F13", "F04"], False),
    ("2023-11-09", 1247, 586,  0.0,  "출고가 6.95% 인상 1,166 → 1,247원 (원가)", ["F04", "F03"], False),
    ("2023-12-22", 1115, 586,  0.22, "기준판매비율 22% 적용 → 출고가 1,115원 (세금 감소)", ["F01", "F03"], False),
    ("2026-01-01", None, 586,  0.232, "기준판매비율 23.2% → 반출가격이 그대로라면 출고가 약 1,108원", ["F02"], True),
]
# 맥주 1L당 주세 (근거: F09·F05) / 생맥주 80% (F10)
BEER_TIMELINE = [  # (시작일, 1L당 주세, 설명, 근거)
    ("2022-01-01", 834.4, "1L당 834.4원 (2022.4 인상 전)", ["F09"]),
    ("2022-04-01", 855.2, "맥주 주세 20.8원 인상 → 1L당 855.2원", ["F09"]),
    ("2023-04-01", 885.7, "맥주 주세 30.5원 인상 → 1L당 885.7원", ["F09", "F05"]),
]
BEER_PRICE_EVENTS = [("2023-11-09", "하이트진로 맥주 출고가 평균 6.8% 인상", ["F15"]),
                     ("2025-05-28", "하이트진로 맥주 출고가 평균 2.7% 인상 (원부자재)", ["F15"])]
DRAFT_END = "2026-12-31"   # 생맥주 경감 현행 종료일 (F10)
SUPPORTED_FROM = {"소주": "2022-02-23", "맥주": "2022-01-01"}


def _d(x):
    x = str(x).strip().replace(".", "-").replace("/", "-")
    parts = x.split("-")
    y = parts[0]; m = parts[1].zfill(2) if len(parts) > 1 and parts[1] else "07"
    dd = parts[2].zfill(2) if len(parts) > 2 and parts[2] else "15"
    return f"{y}-{m}-{dd}"


def _soju_state(date):
    st = [r for r in SOJU_TIMELINE if r[0] <= date][-1]
    start, factory, rp, ratio, desc, src, assumed = st
    if rp is None:   # 1,166원 시기: 공개된 출고가에서 반출가격 역산 (출고가 = 반출 × (1 + 0.72×1.3) × 1.1)
        rp = factory / (1 + TAX["vat_rate"]) / (1 + TAX["soju_rate"] * (1 + TAX["edu_rate"]))
        note = "반출가격은 공개 출고가 1,166원에서 역산"
    else:
        note = None
    f = soju_factory(rp, ratio)
    return {"기간시작": start, "출고가": factory if factory else round(f["출고가"]), "반출가격": rp,
            "주세": f["주세"], "교육세": f["교육세"], "기준판매비율": ratio, "근거": src,
            "가정": ["참이슬 후레쉬 360ml 기준 (브랜드마다 출고가 변화가 다름, F16)"]
                    + (["2026년 출고가 공개치 없음: 반출가격 586원이 그대로라고 가정"] if assumed else []) + ([note] if note else [])}


def _beer_state(date, volume_ml, draft):
    start, rate, desc, src = [r for r in BEER_TIMELINE if r[0] <= date][-1]
    factor, gaj = 1.0, []
    if draft:
        if date <= DRAFT_END:
            factor = TAX["draft_beer_factor"]
        else:
            gaj.append("2027년 이후 생맥주: 정부 세제개편안대로 경감이 끝난다고 가정 (국회 연장안 있음, 확정 전)")
    liquor = volume_ml / 1000 * rate * factor
    return {"기간시작": start, "리터당주세": rate * factor, "주세": liquor, "교육세": liquor * TAX["edu_rate"],
            "근거": src + (["F10"] if draft else []), "가정": gaj}


def price_change(kind, old_price, new_price, old_date, new_date=None, volume_ml=None, draft=False):
    """두 시점의 메뉴 가격 차이를 세금 제도 변화 / 출고가 변화 / 부가세 / 나머지로 나눔. new_date 없으면 오늘."""
    if not new_date:
        import datetime
        new_date = datetime.date.today().isoformat()
    if old_date in (None, ""):
        return {"오류": "지난번이 언제였는지(연도, 가능하면 월)를 알려 주세요."}
    a, b = _d(old_date), _d(new_date)
    if a > b: a, b, old_price, new_price = b, a, new_price, old_price
    if a < SUPPORTED_FROM[kind]:
        return {"오류": f"{kind}는 {SUPPORTED_FROM[kind][:7]} 이후만 근거 자료가 있어요."}
    diff = new_price - old_price
    vat = diff * TAX["vat_rate"] / (1 + TAX["vat_rate"])
    if kind == "소주":
        s0, s1 = _soju_state(a), _soju_state(b)
        events = [(r[0], r[4], r[5]) for r in SOJU_TIMELINE if a < r[0] <= b]
        maker = s1["반출가격"] - s0["반출가격"]
    else:
        vol = volume_ml or 500
        s0, s1 = _beer_state(a, vol, draft), _beer_state(b, vol, draft)
        events = [(r[0], r[2], r[3]) for r in BEER_TIMELINE if a < r[0] <= b] + \
                 [e for e in BEER_PRICE_EVENTS if a < e[0] <= b]
        if draft and a <= DRAFT_END < b:
            events.append(("2027-01-01", "생맥주 주세 경감 종료 (정부안, 확정 전)", ["F10"]))
        maker = None      # 맥주 출고가 원 단위 공개치 없음
    tax_policy = (s1["주세"] + s1["교육세"]) - (s0["주세"] + s0["교육세"])
    parts = {"세금 제도 변화(주세+교육세)": tax_policy, "가격 따라 늘어난 부가세": vat}
    if maker is not None:
        parts["제조사 반출가격 변화"] = maker
        parts["유통·가게 쪽 변화"] = diff - tax_policy - vat - maker
    else:
        parts["제조사·유통·가게 쪽 변화(분리 자료 없음)"] = diff - tax_policy - vat
    tax_total = tax_policy + vat                                   # 세금 합계 변화 = 제도 변화 + 부가세
    big = max(parts, key=lambda k: parts[k])
    summary = (f"{a[:7]} {old_price:,}원 → {b[:7]} {new_price:,}원, {diff:+,}원. "
               f"세금 제도 변화는 {tax_policy:+,.0f}원, 가격이 오른 만큼 늘어난 부가세는 {vat:+,.0f}원으로 "
               + (f"세금 합계 변화는 {round(tax_total):+,}원" if round(tax_total) else "세금 합계 변화는 0원")
               + ("(거의 그대로)" if abs(tax_total) < 50 else "") + "이다. "
               f"차이에서 가장 큰 몫은 {big} {parts[big]:+,.0f}원이다.")
    return {"요약": summary, "종류": kind, "이전": {"날짜": a[:7], "가격": old_price, "공장단계": s0},
            "현재": {"날짜": b[:7], "가격": new_price, "공장단계": s1}, "가격차이": diff,
            "구성": parts, "사이에있었던일": [(d[:7], e, src) for d, e, src in sorted(events)],
            "가정": sorted(set(s0["가정"] + s1["가정"])),
            "근거": sorted(set(s0["근거"] + s1["근거"] + [x for e in events for x in e[2]] + ["F07", "F14"]))}

# %% [data]
# ============================================================
# ③ KOSIS 데이터 도구 — 술값 질문 에이전트가 고르는 함수들
# ============================================================
import re, json
import pandas as pd

KOSIS_CSV = "data/kosis_cpi_purpose_national_1990-2024.csv"   # KOSIS DT_1J22001 원본 (파일명만 영문으로 변경)
ALIASES = {
    "전체": "0 총지수", "총지수": "0 총지수", "전체물가": "0 총지수", "물가": "0 총지수",
    "주류": "02.1 주류", "술": "02.1 주류", "소주": "소주", "맥주": "맥주",
    "식료품": "01 식료품 및 비주류음료", "의류": "03 의류 및 신발",
    "공과비": "04 주택, 수도, 전기 및 연료", "주거": "04 주택, 수도, 전기 및 연료",
    "가정용품": "05 가정용품 및 가사 서비스", "보건": "06 보건", "교통": "07 교통",
    "통신": "08 통신", "문화": "09 오락 및 문화", "오락": "09 오락 및 문화",
    "교육": "10 교육", "외식": "11 음식 및 숙박", "음식 및 숙박": "11 음식 및 숙박",
    "담배": "02.2 담배",
}
ITEMS_EXCLUDED = {"막걸리"}   # 발표 범위: 소주·맥주


def load_kosis(path=KOSIS_CSV):
    raw = pd.read_csv(path, encoding="utf-8-sig").copy()
    raw["항목"] = raw["지출목적별"].astype(str).str.replace("　", "").str.strip()
    raw = raw.drop_duplicates("항목", keep="first")          # '주류' 소계 중복 행 제거
    raw = raw[~raw["항목"].isin(ITEMS_EXCLUDED)]
    months = [c for c in raw.columns if re.fullmatch(r"\d{4}\.\d{2}", c)]
    df = raw.set_index("항목")[months].apply(pd.to_numeric, errors="coerce").T
    df.index = pd.PeriodIndex(df.index.str.replace(".", "-"), freq="M")
    return df


def _col(df, item):
    key = ALIASES.get(item, item)
    if key not in df.columns:
        raise KeyError(f"'{item}' 항목이 없습니다. 가능: {sorted(ALIASES)}")
    return key


def _yearly(df, key):
    return df[key].groupby(df.index.year).mean()


def cpi_change(df, item, start_year, end_year):
    """연평균 지수 기준 상승률(%)."""
    key = _col(df, item); y = _yearly(df, key)
    a, b = float(y[int(start_year)]), float(y[int(end_year)])
    return {"항목": key, "시작연도": int(start_year), "끝연도": int(end_year),
            "시작지수": round(a, 3), "끝지수": round(b, 3), "상승률%": round((b / a - 1) * 100, 2)}


def cpi_compare(df, items, start_year, end_year):
    """여러 항목 상승률 + 전체물가 대비 차이(%p)."""
    base = cpi_change(df, "전체", start_year, end_year)
    rows = [cpi_change(df, it, start_year, end_year) for it in items]
    for r in rows:
        r["전체대비%p"] = round(r["상승률%"] - base["상승률%"], 2)
    return {"기준_전체물가": base, "항목별": rows}


def cpi_yoy(df, item, year):
    """전년 대비 상승률(연평균)."""
    r = cpi_change(df, item, int(year) - 1, int(year))
    r["설명"] = f"{int(year)-1}년 → {int(year)}년 연평균 지수 변화"
    return r


def _korean_font():
    """그래프 한글 표시: koreanize-matplotlib, 없으면 설치된 한글 글꼴을 찾아 지정."""
    import matplotlib
    try:
        import koreanize_matplotlib  # noqa: F401
        return
    except Exception:
        pass
    from matplotlib import font_manager
    for name in ["NanumGothic", "Malgun Gothic", "AppleGothic", "Noto Sans CJK KR", "Noto Sans KR"]:
        if any(f.name == name for f in font_manager.fontManager.ttflist):
            matplotlib.rcParams["font.family"] = name
            matplotlib.rcParams["axes.unicode_minus"] = False
            return
    print("한글 글꼴을 찾지 못했습니다: pip install koreanize-matplotlib setuptools")


def cpi_plot(df, items, start_year, end_year, path="cpi_plot.png"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    _korean_font()
    fig, ax = plt.subplots(figsize=(8, 4))
    for it in ["전체"] + [i for i in items if i not in ("전체", "총지수")]:
        key = _col(df, it); y = _yearly(df, key).loc[int(start_year):int(end_year)]
        ax.plot(y.index, y.values, ls="--" if it == "전체" else "-",
                lw=2.5 if it != "전체" else 1.5, label=it)
    ax.axhline(100, color="gray", lw=0.8)
    ax.set_title(f"소비자물가지수 연평균 (2020=100), {start_year}–{end_year}")
    ax.set_ylabel("지수"); ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return {"그래프": path, "항목": items, "기간": [int(start_year), int(end_year)]}

# %% [rag]
# ============================================================
# ④ RAG 검색 — Colab에서는 다국어 임베딩, 없으면 TF-IDF로 대체
# ============================================================
import numpy as np


class FactRetriever:
    def __init__(self, facts, embed_model=None):
        self.facts = facts
        self.docs = [f["title"] + " " + f["text"] for f in facts]
        self.model = embed_model
        if embed_model is not None:     # sentence-transformers (e5: 'passage:' 접두사)
            self.mat = embed_model.encode(["passage: " + d for d in self.docs], normalize_embeddings=True)
        else:
            from sklearn.feature_extraction.text import TfidfVectorizer
            self.vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 3))
            self.mat = self.vec.fit_transform(self.docs)

    def search(self, query, k=3):
        if self.model is not None:
            q = self.model.encode(["query: " + query], normalize_embeddings=True)
            sims = (self.mat @ q.T).ravel()
        else:
            sims = (self.mat @ self.vec.transform([query]).T).toarray().ravel()
        idx = np.argsort(-sims)[:k]
        return [dict(self.facts[i], score=round(float(sims[i]), 3)) for i in idx]

    def get(self, fid):
        return next(f for f in self.facts if f["id"] == fid)

# %% [agent]
# ============================================================
# ⑤ 술값 질문 에이전트 — LLM이 도구를 고르고(JSON), 결과를 설명
#    + 숫자 검증기: 답변 속 숫자가 계산 결과/근거에 없으면 템플릿 답변으로 교체
# ============================================================
TOOL_SPEC = """사용할 수 있는 도구:
1. cpi_change(item, start_year, end_year): 한 항목의 물가 상승률
2. cpi_compare(items, start_year, end_year): 여러 항목 상승률과 전체물가 대비 차이(%p)
3. cpi_yoy(item, year): 전년 대비 상승률
4. cpi_plot(items, start_year, end_year): 그래프 그리기
5. anatomize(kind, menu_price, volume_ml, draft): 소주/맥주 한 병 가격을 세금·제조사·가게 몫으로 해부
6. price_change(kind, old_price, new_price, old_date, new_date): 예전 가격과 지금 가격 차이를 세금·제조사·가게 몫으로 나눔 (날짜는 "2023-06"처럼)
7. search_facts(query): 세금 제도·정책 근거 검색
item 값: 전체, 주류, 소주, 맥주, 식료품, 공과비, 문화, 교육, 외식, 교통, 통신, 의류, 보건, 담배
연도 범위: 1990~2024"""

ROUTER_PROMPT = TOOL_SPEC + """

질문에 맞는 도구 하나를 골라 JSON 한 줄로만 답하세요. 설명은 쓰지 마세요.
예시)
질문: 2020년부터 2024년까지 소주 물가 얼마나 올랐어?
{"tool": "cpi_change", "args": {"item": "소주", "start_year": 2020, "end_year": 2024}}
질문: 2021~2024년 소주랑 맥주가 전체 물가보다 덜 올랐어?
{"tool": "cpi_compare", "args": {"items": ["소주", "맥주"], "start_year": 2021, "end_year": 2024}}
질문: 2022년 맥주 물가 전년 대비 몇 % 올랐어?
{"tool": "cpi_yoy", "args": {"item": "맥주", "year": 2022}}
질문: 식당에서 소주 6000원이면 세금이 얼마야?
{"tool": "anatomize", "args": {"kind": "소주", "menu_price": 6000}}
질문: 2023년 6월엔 소주 6000원이었는데 지금 7000원이야. 왜 올랐어?
{"tool": "price_change", "args": {"kind": "소주", "old_price": 6000, "new_price": 7000, "old_date": "2023-06"}}
질문: 기준판매비율이 뭐야?
{"tool": "search_facts", "args": {"query": "기준판매비율"}}

질문: """

EXPLAIN_PROMPT = """당신은 술값을 설명하는 도우미입니다. 아래 [계산 결과]와 [근거]에 있는 숫자만 사용하세요.
규칙:
1. [계산 결과]에 '요약'이 있으면 첫 문장은 그 요약을 그대로 옮기세요. 요약과 반대되는 해석을 하지 마세요.
2. 새로운 숫자·날짜를 만들거나 추측하지 마세요. 날짜는 계산 결과에 적힌 연월까지만 쓰세요.
3. 공장 출고가는 메뉴판 가격이 아닙니다. 둘을 섞지 마세요.
4. 3~4문장으로, 근거 카드 id를 (F03)처럼 괄호로 표시하세요.
{lang_rule}
[질문] {question}
[계산 결과] {result}
[근거] {facts}
답변:"""


def extract_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


def rule_router(q):
    """LLM이 JSON을 못 만들었을 때 쓰는 규칙 기반 예비 라우터."""
    years = [int(y) for y in re.findall(r"(19[9]\d|20[0-2]\d)", q)]
    items = [k for k in ["소주", "맥주", "주류", "식료품", "공과비", "문화", "교육", "외식", "교통", "통신", "담배"] if k in q]
    prices = [int(p.replace(",", "")) for p in re.findall(r"(\d[\d,]{2,})\s*원", q)]
    if len(prices) >= 2 and any(k in q for k in ["소주", "맥주"]):
        ym = re.search(r"(20[2-3]\d)\s*[년.-]?\s*(\d{1,2})?\s*월?", q)
        od = (ym.group(1) + ("-" + ym.group(2) if ym.group(2) else "")) if ym else None
        return {"tool": "price_change", "args": {"kind": "맥주" if "맥주" in q else "소주", "old_price": prices[0],
                                                  "new_price": prices[1], "old_date": od, "draft": "생" in q}}
    price = re.search(r"(\d[\d,]{2,})\s*원", q)
    if price and any(k in q for k in ["소주", "맥주"]):
        return {"tool": "anatomize", "args": {"kind": "맥주" if "맥주" in q else "소주",
                                              "menu_price": int(price.group(1).replace(",", ""))}}
    if any(k in q for k in ["그래프", "그려", "차트"]):
        return {"tool": "cpi_plot", "args": {"items": items or ["주류"], "start_year": min(years or [2015]), "end_year": max(years or [2024])}}
    if len(years) == 1 and items:
        return {"tool": "cpi_yoy", "args": {"item": items[0], "year": years[0]}}
    if len(years) >= 2 and len(items) >= 2 or (len(years) >= 2 and "전체" in q and items):
        return {"tool": "cpi_compare", "args": {"items": items, "start_year": min(years), "end_year": max(years)}}
    if len(years) >= 2 and items:
        return {"tool": "cpi_change", "args": {"item": items[0], "start_year": min(years), "end_year": max(years)}}
    return {"tool": "search_facts", "args": {"query": q}}


def _numbers(text):
    text = re.sub(r"F\d{2}", " ", text)          # 근거 카드 id(F03)는 숫자로 보지 않음
    return [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", text) if x.strip("-,.")]


def verify_numbers(answer, *sources):
    """답변 속 숫자가 계산 결과·근거·질문에 있는지 확인 (반올림 허용)."""
    allowed = set()
    for s in sources:
        for v in _numbers(s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)):
            for d in (0, 1, 2):
                allowed.add(round(v, d)); allowed.add(round(abs(v), d))
            allowed.add(float(int(v)))
    bad = []
    for v in _numbers(answer):
        if v < 10 and float(v).is_integer():   # 1~3문장, (F03)의 3 같은 작은 수는 통과
            continue
        if not any(abs(v - a) <= 0.051 for a in allowed):
            bad.append(v)
    return len(bad) == 0, bad


class SoolAgent:
    def __init__(self, df, retriever, llm=None):
        self.df, self.ret, self.llm = df, retriever, llm
        self.tools = {
            "cpi_change": lambda **a: cpi_change(self.df, **a),
            "cpi_compare": lambda **a: cpi_compare(self.df, **a),
            "cpi_yoy": lambda **a: cpi_yoy(self.df, **a),
            "cpi_plot": lambda **a: cpi_plot(self.df, **a),
            "anatomize": lambda **a: anatomize(**a),
            "price_change": lambda **a: price_change(**a),
            "search_facts": lambda **a: [{k: f[k] for k in ("id", "title", "text")} for f in self.ret.search(a["query"], 3)],
        }

    def route(self, q):
        if self.llm is not None:
            plan = extract_json(self.llm(ROUTER_PROMPT + q + "\n"))
            if plan and plan.get("tool") in self.tools and isinstance(plan.get("args"), dict):
                return plan, "LLM"
        return rule_router(q), "규칙(예비)"

    def ask(self, q, lang="ko"):
        plan, by = self.route(q)
        try:
            result = self.tools[plan["tool"]](**plan["args"])
        except Exception as e:                      # 잘못된 인자 → 예비 라우터로 재시도
            plan, by = rule_router(q), f"규칙(예비, LLM 인자 오류: {e})"
            result = self.tools[plan["tool"]](**plan["args"])
        facts = self.ret.search(q, k=3)
        if plan["tool"].startswith("cpi") and all(f["id"] != "F12" for f in facts):
            facts = facts[:2] + [dict(self.ret.get("F12"), score=None)]   # 물가 질문엔 KOSIS 출처 카드 고정
        fact_txt = " / ".join(f"({f['id']}) {f['text']}" for f in facts)
        res_txt = json.dumps(result, ensure_ascii=False, default=str)
        answer, verified, bad = None, False, []
        if self.llm is not None:
            lang_rule = "답변은 한국어로." if lang == "ko" else "Answer in English."
            answer = self.llm(EXPLAIN_PROMPT.format(lang_rule=lang_rule, question=q,
                                                    result=res_txt, facts=fact_txt)).strip()
            verified, bad = verify_numbers(answer, res_txt, fact_txt, q)
        if not verified:
            answer = template_answer(plan, result) + (f"\n(LLM 답변에 근거 없는 숫자 {bad}가 있어 계산 결과로 대체)" if bad else "")
        return {"질문": q, "도구선택": plan, "선택방식": by, "결과": result,
                "근거": [(f["id"], f["title"], f["url"]) for f in facts], "답변": answer, "숫자검증통과": verified}


def template_answer(plan, r):
    t = plan["tool"]
    if t == "cpi_change" or t == "cpi_yoy":
        return f"{r['항목']} 지수는 {r['시작연도']}년 {r['시작지수']}에서 {r['끝연도']}년 {r['끝지수']}로 {r['상승률%']}% 변했습니다. (KOSIS, F12)"
    if t == "cpi_compare":
        b = r["기준_전체물가"]
        rows = ", ".join(f"{x['항목']} {x['상승률%']}%(전체 대비 {x['전체대비%p']:+}%p)" for x in r["항목별"])
        return f"{b['시작연도']}→{b['끝연도']}년 전체 물가는 {b['상승률%']}% 올랐고, {rows}입니다. (KOSIS, F12)"
    if t == "anatomize":
        m = r.get("메뉴판")
        if not m:
            return json.dumps(r["공장단계"], ensure_ascii=False)
        parts = ", ".join(f"{k} {v:,.0f}원" for k, v in m["구성"].items())
        return f"{m['요약']} 구성: {r['종류']} {m['메뉴가']:,}원 = {parts}."
    if t == "price_change":
        if "오류" in r:
            return r["오류"]
        ev = " / ".join(f"{d[:7]} {e}" for d, e, _ in r["사이에있었던일"]) or "기록된 세금·출고가 변화 없음"
        parts = ", ".join(f"{k} {v:+,.0f}원" for k, v in r["구성"].items())
        return f"{r['요약']} 그 사이: {ev}. 차이 구성: {parts}."
    if t == "cpi_plot":
        return f"{r['기간'][0]}~{r['기간'][1]}년 {', '.join(r['항목'])} 그래프를 {r['그래프']}에 그렸습니다."
    return " ".join(f"({f['id']}) {f['text']}" for f in r)

# %% [menu]
# ============================================================
# ⑥ 메뉴판 사진 → JSON (VLM 구조화 출력) → 해부
# ============================================================
MENU_PROMPT = """이 메뉴판 사진에서 술 메뉴만 찾아 JSON 배열로만 답하세요.
각 항목: {"name": 메뉴 이름, "type": "소주" 또는 "맥주" 또는 "기타", "volume_ml": 용량(없으면 null), "draft": 생맥주면 true, "price": 가격(숫자)}
사진에 보이는 글자만 쓰고, 보이지 않는 값은 null로 두세요."""

SOJU_WORDS = ["소주", "참이슬", "처음처럼", "진로", "새로", "좋은데이", "대선", "잎새주", "한라산", "이제우린", "c1", "맑은린"]
BEER_WORDS = ["맥주", "생맥", "카스", "테라", "켈리", "하이트", "클라우드", "하이네켄", "칭따오", "아사히", "beer"]


def parse_menu(text):
    m = re.search(r"\[.*\]", text, re.S)
    items = json.loads(m.group(0)) if m else []
    out = []
    for it in items:
        name = str(it.get("name", ""))
        p = it.get("price")
        price = int(re.sub(r"[^\d]", "", str(p))) if p not in (None, "") and re.search(r"\d", str(p)) else None
        t = it.get("type")
        low = name.lower()
        if any(w in low for w in SOJU_WORDS): t = "소주"         # 이름으로 한 번 더 확인
        elif any(w in low for w in BEER_WORDS): t = "맥주"
        vol = it.get("volume_ml")
        vol = int(re.sub(r"[^\d]", "", str(vol))) if vol not in (None, "") and re.search(r"\d", str(vol)) else None
        draft = bool(it.get("draft")) or ("생" in name and t == "맥주")
        out.append({"name": name, "type": t, "volume_ml": vol, "draft": draft, "price": price})
    return out


def anatomize_menu(items, year="2026"):
    res = []
    for it in items:
        if it["type"] in ("소주", "맥주") and it["price"]:
            res.append({"메뉴": it["name"], **anatomize(it["type"], menu_price=it["price"],
                                                       volume_ml=it["volume_ml"], draft=it["draft"], year=year)})
    return res


def explain_anatomy(res, llm=None, lang="ko"):
    """해부 결과를 LLM이 설명 → 숫자 검증 → 실패 시 템플릿."""
    plan = {"tool": "anatomize"}
    tmpl = template_answer(plan, res)
    if llm is None:
        return tmpl, False
    ret_facts = " / ".join(f"({f['id']}) {f['text']}" for f in FACTS if f["id"] in res["근거"])
    res_txt = json.dumps({k: v for k, v in res.items() if k != "근거"}, ensure_ascii=False, default=str)
    q = f"{res.get('메뉴', res['종류'])} 한 병 값은 어디로 가나요?"
    lang_rule = "답변은 한국어로. 금액은 원 단위 정수로 반올림." if lang == "ko" else "Answer in English. Round won amounts to integers."
    ans = llm(EXPLAIN_PROMPT.format(lang_rule=lang_rule, question=q, result=res_txt, facts=ret_facts)).strip()
    ok, bad = verify_numbers(ans, res_txt, ret_facts, q)
    return (ans, True) if ok else (tmpl + f"\n(LLM 설명에 근거 없는 숫자 {bad} → 계산 결과로 대체)", False)


def plot_breakdown(res, path="breakdown.png"):
    """메뉴판 가격 해부를 가로 누적 막대로."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    _korean_font()
    m = res["메뉴판"]; parts = m["구성"]
    colors = ["#C0392B", "#E67E22", "#F1C40F", "#2E86C1", "#7F8C8D"]
    fig, ax = plt.subplots(figsize=(8, 2.4)); left = 0
    for (k, v), c in zip(parts.items(), colors):
        ax.barh(0, v, left=left, color=c, edgecolor="white")
        if v / m["메뉴가"] > 0.07:
            ax.text(left + v / 2, 0, f"{k.split('(')[0]}\n{v:,.0f}원", ha="center", va="center", fontsize=8,
                    color="white" if c != "#F1C40F" else "black")
        left += v
    ax.set_xlim(0, m["메뉴가"]); ax.set_yticks([])
    ax.legend([f"{k} {v:,.0f}원" for k, v in parts.items()], loc="upper center",
              bbox_to_anchor=(0.5, -0.35), ncol=3, fontsize=7, frameon=False)
    ax.set_title(f"{res.get('메뉴', res['종류'])} {m['메뉴가']:,}원 해부 — 세금 {m['세금비중%']:.1f}%", fontsize=10)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(path, dpi=130); plt.close(fig)
    return path
