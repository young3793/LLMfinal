import re, nbformat as nbf

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
core = open("src/soolxray_core.py", encoding="utf-8").read()
blocks = dict((m.group(1), m.group(2).strip()) for m in re.finditer(r"# %% \[(\w+)\]\n(.*?)(?=\n# %% \[|\Z)", core, re.S))


import gzip as _gz, base64 as _b64, hashlib as _hl, textwrap as _tw
def _embed_args():
    """data 폴더의 KOSIS CSV를 노트북에 넣을 문자열로 (빌드할 때마다 원본에서 새로 만듦)"""
    raw = open("data/kosis_cpi_purpose_national_1990-2024.csv", "rb").read()
    enc = _b64.b64encode(_gz.compress(raw, 9, mtime=0)).decode()
    return {"sha": _hl.sha256(raw).hexdigest()[:16], "embed": "\n".join(_tw.wrap(enc, 100))}

C, M = nbf.v4.new_code_cell, nbf.v4.new_markdown_cell
def colab(src):           # 이 환경(모델 다운로드 불가)에서는 건너뛰고 Colab에서만 실행하는 셀
    c = C(src); c.metadata["tags"] = ["colab-only"]; return c

cells = [
M("""# 🍶 XOOL-RAY — 술값 엑스레이
**한국에서 술을 마시는 누구나 — 메뉴판 사진 한 장으로 술값이 세금·제조사·가게로 어떻게 나뉘는지 보고, "왜 이 가격이지? 왜 지난번이랑 달라?"를 한국어·영어로 물어보는 LLM 서비스**

| 단계 | LLM 기술 | 이 노트북 셀 |
|---|---|---|
| ① 메뉴판 읽기 | VLM(이미지→JSON 구조화 출력) | ⑥ 메뉴 |
| ② 가격 해부 | Tool calling — 숫자는 파이썬 함수가 계산 | ② 계산기 |
| ②-2 가격 변화 | 날짜별 세율·출고가 연표로 \"지난번과 왜 다른지\" 분해 | ②-2 |
| ③ 근거 찾기 | RAG(다국어 임베딩 검색) | ④ RAG |
| ④ 술값 질문 | 에이전트(LLM이 도구 선택) | ⑤ 에이전트 |
| ⑤ 환각 방지 | 숫자 검증기(답변 숫자 ↔ 계산 결과 대조) | ⑤ 에이전트 |

**실행 방법**: 런타임 → 런타임 유형 변경 → **T4 GPU** → 위에서부터 순서대로 실행. 유료 API·키 없음.
**데이터**: KOSIS 소비자물가지수(2020=100) 지출목적별 전국 월별 1990.01~2024.12 (DT_1J22001) · 국세청 고시 · 주세법 · 보도. 모든 숫자에 출처 카드(F01~F12)가 붙어 있습니다."""),
colab("""# 0. 설치 (무료 오픈소스만)
!pip install -q -U accelerate sentence-transformers koreanize-matplotlib gradio
!pip install -q "transformers>=4.49" """),
C("""# 1. 데이터 불러오기 — 업로드 필요 없음. 순서: data 폴더(clone) → GitHub(주소를 넣은 경우) → 노트북에 내장된 원본
import os, gzip, base64, hashlib, urllib.request
KOSIS_CSV = "data/kosis_cpi_purpose_national_1990-2024.csv"     # KOSIS DT_1J22001 원본
GITHUB_RAW = ""      # 선택: "https://raw.githubusercontent.com/<아이디>/<저장소>/main/LLMfinal"
KOSIS_SHA256 = "%(sha)s"                                # 원본 파일 지문(앞 16자리)

def get_data():
    if os.path.exists(KOSIS_CSV):
        return "data 폴더"
    os.makedirs("data", exist_ok=True)
    if GITHUB_RAW:
        try:
            urllib.request.urlretrieve(f"{GITHUB_RAW}/{KOSIS_CSV}", KOSIS_CSV)
            return "GitHub"
        except Exception as e:
            print("GitHub에서 못 받음 → 내장 데이터 사용:", e)
    with open(KOSIS_CSV, "wb") as f:                             # data 폴더의 CSV와 같은 내용(gzip+base64)
        f.write(gzip.decompress(base64.b64decode("".join(KOSIS_EMBED.split()))))
    return "노트북 내장 데이터"

KOSIS_EMBED = \"\"\"
%(embed)s
\"\"\"
how = get_data()
same = hashlib.sha256(open(KOSIS_CSV, "rb").read()).hexdigest()[:16] == KOSIS_SHA256
print(f"데이터 파일: {os.path.exists(KOSIS_CSV)} ({how}) / 원본과 같은 파일: {same}")""" % _embed_args()),
M("## ① 근거 카드 — RAG 지식베이스 (공식 자료·보도만, 출처·날짜 포함)"), C(blocks["facts"]),
M("## ② 술값 해부 계산기 — 숫자는 LLM이 아니라 이 함수가 계산"), C(blocks["tax"]),
M("## ②-2 가격 변화 해부 — \"지난번이랑 왜 달라?\" (세율·출고가 연표)"), C(blocks["change"]),
M("## ③ KOSIS 데이터 도구 — 에이전트가 고르는 함수"), C(blocks["data"]),
M("## ④ RAG 검색기 — Colab: 다국어 임베딩(e5) / 없으면 TF-IDF"), C(blocks["rag"]),
M("## ⑤ 술값 질문 에이전트 + 숫자 검증기"), C(blocks["agent"]),
M("## ⑥ 메뉴판 → JSON → 해부 → 설명·그래프"), C(blocks["menu"]),
M("## ✅ 계산 엔진 자체 검증 — 공식 발표 수치와 대조 (모델 없이 실행)"),
C("""df = load_kosis(KOSIS_CSV)
def check(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"{'✅' if ok else '❌'} {name}: 계산 {got:,.2f} / 공식·기존 {want:,} (±{tol})"); return ok
f0, f22 = soju_factory(586, 0), soju_factory(586, 0.22)
t, b = soju_factory(546.3, 0), beer_tax(500)
c20 = cpi_compare(df, ["소주", "맥주"], 2020, 2024)
res = [
    check("참이슬 출고가 (국세청: 1,247원)", f0["출고가"], 1247, 1.5),
    check("참이슬 세금 (국세청: 661원)", f0["주세"] + f0["교육세"] + f0["출고부가세"], 661, 1.5),
    check("기준판매비율 22% 출고가 (국세청: 1,115원)", f22["출고가"], 1115, 1.0),
    check("택스워치 예시 출고가 (1,163.4원)", t["출고가"], 1163.4, 0.1),
    check("맥주 500ml 주세 (442.85원)", b["주세"], 442.85, 0.01),
    check("맥주 500ml 교육세 (132.85원)", b["교육세"], 132.85, 0.01),
    check("전체물가 2020→2024 (KOSIS 원본 직접 계산 +14.18%)", c20["기준_전체물가"]["상승률%"], 14.18, 0.01),
    check("소주 2020→2024 (+8.52%)", c20["항목별"][0]["상승률%"], 8.52, 0.01),
    check("맥주 2020→2024 (+12.42%)", c20["항목별"][1]["상승률%"], 12.42, 0.01),
    check("역산 반출가격으로 1,166원 출고가 재현 (F04)", soju_factory(price_change("소주", 6000, 7000, "2023-06", "2026-11")["이전"]["공장단계"]["반출가격"], 0)["출고가"], 1166, 0.01),
    check("생맥주 경감 종료 500ml 주세 증가 (보도 88.6원)", beer_tax(500)["주세"] - beer_tax(500, True)["주세"], 88.6, 0.05),
]
print(f"\\n{sum(res)}/{len(res)} 통과")"""),
C("""# 모델 없이 먼저: 규칙 라우터 + 템플릿 답변 (LLM이 없어도 서비스가 멈추지 않는 예비 경로)
ret = FactRetriever(FACTS)          # TF-IDF
agent0 = SoolAgent(df, ret, llm=None)
for q in ["2020~2024년 소주랑 맥주가 전체 물가보다 덜 올랐어?", "식당에서 소주 6000원이면 세금이 얼마야?",
          "2023년 6월엔 소주 6,000원이었는데 지금 7,000원이야. 왜 올랐어?"]:
    out = agent0.ask(q); print("Q:", q); print("도구:", out["도구선택"], "/", out["선택방식"]); print("A:", out["답변"], "\\n")"""),
C("""# 모델 없이: 소주 7,000원 해부 (2023년 보도된 식당 소주 가격, F11) — 사진·GPU 없이 확인
from IPython.display import Image as IPImage, display
r = {"메뉴": "소주 7,000원", **anatomize("소주", menu_price=7000)}
print(explain_anatomy(r)[0])
display(IPImage(plot_breakdown(r, "breakdown_7000.png")))"""),
M("""## 🤖 LLM/VLM 불러오기 — Qwen2.5-VL-3B-Instruct (무료, T4에서 실행)
한 모델이 **메뉴판 사진 읽기 · 도구 선택 · 설명**을 모두 담당합니다. 첫 실행 때 약 7GB를 내려받아 몇 분 걸립니다."""),
colab("""import torch
from PIL import Image
from transformers import AutoProcessor
try:
    from transformers import Qwen2_5_VLForConditionalGeneration as VLM
except ImportError:
    from transformers import AutoModelForImageTextToText as VLM

MODEL_ID = "Qwen/Qwen2.5-VL-3B-Instruct"
assert torch.cuda.is_available(), "런타임 유형을 T4 GPU로 바꿔 주세요"

def load_vlm(dtype):
    m = VLM.from_pretrained(MODEL_ID, torch_dtype=dtype, device_map="auto").eval()
    return m

processor = AutoProcessor.from_pretrained(MODEL_ID)
DTYPE = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
model = load_vlm(DTYPE)

def shrink(img, side=1280):          # 메뉴판 사진이 너무 크면 메모리 절약을 위해 축소
    img = img.convert("RGB"); s = side / max(img.size)
    return img.resize((int(img.width * s), int(img.height * s))) if s < 1 else img

def qwen_chat(prompt, image=None, max_new_tokens=400):
    content = ([{"type": "image"}] if image is not None else []) + [{"type": "text", "text": prompt}]
    text = processor.apply_chat_template([{"role": "user", "content": content}], tokenize=False, add_generation_prompt=True)
    inputs = processor(text=[text], images=[shrink(image)] if image is not None else None,
                       return_tensors="pt").to(model.device)
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
    return processor.batch_decode(out[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)[0]

# 모델 상태 점검: 한국어 답이 이상하면 다른 정밀도로 다시 불러오기
probe = qwen_chat("대한민국의 수도를 한 단어로 답하세요.", max_new_tokens=10)
print("점검:", DTYPE, "→", repr(probe))
if "서울" not in probe and DTYPE == torch.float16:
    del model; torch.cuda.empty_cache()
    DTYPE = torch.bfloat16; model = load_vlm(DTYPE)
    print("bf16으로 다시 로드:", repr(qwen_chat("대한민국의 수도를 한 단어로 답하세요.", max_new_tokens=10)))
llm = lambda p: qwen_chat(p)"""),
colab("""# RAG 임베딩: 다국어 e5-small (무료) — TF-IDF 대신 의미 검색
from sentence_transformers import SentenceTransformer
emb = SentenceTransformer("intfloat/multilingual-e5-small")
ret = FactRetriever(FACTS, embed_model=emb)
for q in ["기준판매비율이 뭐야?", "생맥주 세금 오르나요?", "Why is beer taxed by volume?"]:
    print(q, "→", [(f["id"], f["score"]) for f in ret.search(q, 3)])"""),
M("""## 📸 시연 ① 술값 해부기 — 메뉴판 사진 (없어도 실행됨)
- **사진이 있으면:** 업로드 창에서 직접 찍은 메뉴판 사진을 고르세요. VLM이 가격을 읽습니다.
- **사진이 없으면:** `USE_PHOTO = False`로 두거나 업로드 창에서 취소하세요. 2023년 보도된 식당 소주 가격 7,000원(F11)으로 해부합니다."""),
colab("""from IPython.display import Image as IPImage, display
USE_PHOTO = True                     # 사진 없이 하려면 False
MANUAL_ITEMS = [{"name": "소주 (보도 가격 예시, F11)", "type": "소주", "volume_ml": None, "draft": False, "price": 7000}]

items = []
if USE_PHOTO:
    try:
        from google.colab import files
        up = files.upload()                                  # 취소하면 사진 없이 진행
        if up:
            photo = Image.open(next(iter(up)))
            raw = qwen_chat(MENU_PROMPT, image=photo, max_new_tokens=500)
            print("VLM 원본 출력:\\n", raw)
            items = parse_menu(raw)
            print("\\n파싱 결과:"); [print(" ", it) for it in items]
    except Exception as e:
        print("사진을 읽지 못했어요:", e)
# 사진에서 잘못 읽은 가격은 여기서 고친 뒤 다시 실행하세요. 예: items[0]["price"] = 5000
results = anatomize_menu(items)
if not results:
    print("사진 없이 진행합니다 → 소주 7,000원 예시")
    results = anatomize_menu(MANUAL_ITEMS)
for r in results:
    text, verified = explain_anatomy(r, llm)
    print("\\n▶", r["메뉴"], "| 가정:", "; ".join(r["가정"]))
    print(text, "\\n숫자 검증:", "통과" if verified else "템플릿으로 대체")
    display(IPImage(plot_breakdown(r, f"breakdown_{r['메뉴'][:6]}.png")))"""),
M("## 💬 시연 ② 술값 질문 에이전트 — LLM이 도구를 고르고 설명"),
colab("""agent = SoolAgent(df, ret, llm=llm)
questions = [
    "2020년부터 2024년까지 소주랑 맥주가 전체 물가보다 덜 올랐어?",
    "2022년 소주 물가 전년 대비 몇 % 올랐어?",
    "생맥주 세금은 앞으로 어떻게 돼?",
    "2023년 6월엔 소주 6,000원이었는데 지금 7,000원이야. 왜 올랐어?",
    "주류랑 외식 2015~2024 그래프 그려줘",
]
for q in questions:
    out = agent.ask(q)
    print("Q:", q); print("  도구:", out["도구선택"], f"({out['선택방식']})")
    print("  A:", out["답변"]); print("  숫자 검증:", out["숫자검증통과"], "| 근거:", [x[0] for x in out["근거"]], "\\n")
    if out["도구선택"]["tool"] == "cpi_plot": display(IPImage(out["결과"]["그래프"]))
print(agent.ask("How much tax is in a 6,000 won bottle of soju?", lang="en")["답변"])
print(agent.ask("Soju was 6,000 won in June 2023 and now it's 7,000 won. Why?", lang="en")["답변"])"""),
M("## 🌐 웹 데모 (Gradio, 무료 공유 링크)"),
colab("""import gradio as gr, pandas as pd, json

def ui_menu(img, manual_kind, manual_price):
    if img is not None:
        items = parse_menu(qwen_chat(MENU_PROMPT, image=img, max_new_tokens=500))
    else:
        items = [{"name": manual_kind, "type": manual_kind, "volume_ml": None, "draft": False, "price": int(manual_price)}]
    rs = anatomize_menu(items)
    if not rs:
        return "소주·맥주 가격을 찾지 못했어요. 아래에 직접 입력해 보세요.", None, pd.DataFrame(items)
    r = rs[0]; text, ok = explain_anatomy(r, llm)
    table = pd.DataFrame([{"항목": k, "금액(원)": round(v)} for k, v in r["메뉴판"]["구성"].items()])
    return f"{text}\\n\\n[가정] " + " / ".join(r["가정"]) + f"\\n[숫자 검증] {'통과' if ok else '템플릿 대체'}", plot_breakdown(r), table

def ui_change(kind, old_p, new_p, old_d, draft, lang):
    r = price_change(kind, int(old_p), int(new_p), old_d, volume_ml=500, draft=draft)
    if "오류" in r:
        return r["오류"], None
    res_txt = json.dumps(r, ensure_ascii=False, default=str)
    facts = " / ".join(f"({f['id']}) {f['text']}" for f in FACTS if f["id"] in r["근거"])
    q = f"{kind}가 {old_d}엔 {int(old_p)}원, 지금 {int(new_p)}원이에요. 왜 달라졌나요?"
    rule = "답변은 한국어로." if lang == "한국어" else "Answer in English."
    ans = llm(EXPLAIN_PROMPT.format(lang_rule=rule, question=q, result=res_txt, facts=facts)).strip()
    ok, bad = verify_numbers(ans, res_txt, facts, q)
    if not ok: ans = template_answer({"tool": "price_change"}, r)
    table = pd.DataFrame([{"항목": k, "금액(원)": round(v)} for k, v in r["구성"].items()])
    return ans + "\\n\\n[가정] " + " / ".join(r["가정"]) + f"\\n[숫자 검증] {'통과' if ok else '템플릿 대체'}", table

def ui_ask(q, lang):
    out = agent.ask(q, lang="en" if lang == "English" else "ko")
    img = out["결과"]["그래프"] if out["도구선택"]["tool"] == "cpi_plot" else None
    src = "\\n".join(f"{i} {t} — {u}" for i, t, u in out["근거"])
    return out["답변"], img, f"{out['도구선택']}  ({out['선택방식']})\\n\\n근거:\\n{src}"

with gr.Blocks(title="XOOL-RAY") as demo:
    gr.Markdown("# 🍶 XOOL-RAY — 내 술값, 어디로 가나?")
    with gr.Tab("술값 해부기"):
        with gr.Row():
            img = gr.Image(type="pil", label="메뉴판 사진")
            with gr.Column():
                kind = gr.Radio(["소주", "맥주"], value="소주", label="(사진 없이) 종류")
                price = gr.Number(label="(사진 없이) 메뉴판 가격(원)", precision=0)
                btn = gr.Button("해부하기", variant="primary")
        out_t, out_i, out_df = gr.Textbox(label="설명"), gr.Image(label="가격 해부"), gr.Dataframe(label="구성")
        btn.click(ui_menu, [img, kind, price], [out_t, out_i, out_df])
    with gr.Tab("지난번이랑 왜 달라? / Why changed?"):
        with gr.Row():
            c_kind = gr.Radio(["소주", "맥주"], value="소주", label="종류")
            c_draft = gr.Checkbox(label="생맥주")
            c_lang = gr.Radio(["한국어", "English"], value="한국어", label="답변 언어")
        with gr.Row():
            c_old = gr.Number(label="지난번 가격(원)", precision=0)
            c_date = gr.Textbox(label="지난번 시기 (예: 2023-06)")
            c_new = gr.Number(label="지금 가격(원)", precision=0)
        c_btn = gr.Button("비교하기", variant="primary")
        c_out, c_tbl = gr.Textbox(label="설명"), gr.Dataframe(label="차이 구성")
        c_btn.click(ui_change, [c_kind, c_old, c_new, c_date, c_draft, c_lang], [c_out, c_tbl])
    with gr.Tab("술값에 질문하기 / Ask"):
        q = gr.Textbox(label="질문", placeholder="2020~2024년 소주는 전체 물가보다 덜 올랐어?")
        lang = gr.Radio(["한국어", "English"], value="한국어", label="답변 언어")
        ask = gr.Button("질문", variant="primary")
        a_t, a_i, a_dbg = gr.Textbox(label="답변"), gr.Image(label="그래프"), gr.Textbox(label="에이전트가 고른 도구·근거")
        ask.click(ui_ask, [q, lang], [a_t, a_i, a_dbg])
demo.launch(share=True)"""),
]
nb = nbf.v4.new_notebook(cells=cells)
nb.metadata = {"accelerator": "GPU", "colab": {"gpuType": "T4", "provenance": []},
               "kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}}
nbf.write(nb, "XOOL-RAY.ipynb")
local = nbf.v4.new_notebook(cells=[c for c in cells if "colab-only" not in c.metadata.get("tags", [])], metadata=nb.metadata)
import tempfile
nbf.write(local, os.path.join(tempfile.gettempdir(), "_local_test.ipynb"))   # 모델 셀을 뺀 로컬 테스트용
print(len(cells), "cells;", len(local.cells), "local")
