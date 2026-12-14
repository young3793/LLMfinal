"""데이터 2차 검증: 분석에 쓰는 CSV가 KOSIS에서 받은 원본 엑셀(data/raw)과 모든 달·모든 항목에서 같은 값인지 확인"""
import os, sys, hashlib, warnings
import pandas as pd
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0, "src")
from soolxray_core import load_kosis, KOSIS_CSV

raw = pd.read_excel("data/raw/kosis_DT_1J22001_original_download.xlsx", header=None)
months = [f"{float(v):.2f}" for v in raw.iloc[0, 2:]]
names = raw.iloc[1:, 1].astype(str).str.replace("　", "").str.strip()
xl = pd.DataFrame(raw.iloc[1:, 2:].values, index=names, columns=months).apply(pd.to_numeric, errors="coerce")
xl = xl[~xl.index.duplicated(keep="first")]

csv_df = load_kosis(KOSIS_CSV)                       # 분석 코드가 실제로 읽는 형태
checked, bad = 0, []
for item in csv_df.columns:
    for p, v in csv_df[item].items():
        m = f"{p.year}.{p.month:02d}"
        x = xl.loc[item, m]
        checked += 1
        if not (pd.isna(v) and pd.isna(x)) and abs(float(v) - float(x)) > 1e-9:
            bad.append((item, m, v, x))
print(f"항목 {len(csv_df.columns)}개 × {len(csv_df)}개월 = {checked}개 값 비교, 불일치 {len(bad)}개")
print("기간:", csv_df.index.min(), "~", csv_df.index.max())
for f in [KOSIS_CSV, "data/raw/kosis_DT_1J22001_original_download.xlsx"]:
    print("sha256", hashlib.sha256(open(f, "rb").read()).hexdigest()[:16], f)
sys.exit(1 if bad else 0)
