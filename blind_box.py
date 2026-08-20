"""
blind_box.py
「盲盒抽籤」核心邏輯：從篩選後的景點清單中隨機抽出一個（或多個）景點。
"""
import pandas as pd


def draw_one(df: pd.DataFrame):
    """從 df 中隨機抽出一筆景點，回傳一個 pandas.Series；若 df 是空的則回傳 None"""
    if df.empty:
        return None
    return df.sample(n=1).iloc[0]


def draw_multiple(df: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    """一次抽出 n 筆景點（不重複），若可抽數量不足 n 筆則盡量抽"""
    n = min(n, len(df))
    if n == 0:
        return df.iloc[0:0]
    return df.sample(n=n)


if __name__ == "__main__":
    from data_loader import load_spots, filter_spots

    df = load_spots("spots.csv")
    filtered = filter_spots(df, region="台北")

    print("=== 單抽測試 ===")
    pick = draw_one(filtered)
    if pick is not None:
        print(f"抽到：{pick['店名']}（{pick['地區']} / {pick['類型']}）")
        print(f"備註：{pick['備註']}")

    print("\n=== 連續抽 3 個測試（像抽卡一樣）===")
    picks = draw_multiple(df, n=3)
    for _, row in picks.iterrows():
        print(f"- {row['店名']}（{row['地區']} / {row['類型']}）")
