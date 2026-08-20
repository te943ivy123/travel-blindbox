"""
data_loader.py
負責讀取「IG收藏景點」整理成的 CSV，並依條件篩選。
"""
import pandas as pd


def load_spots(csv_path: str = "spots.csv") -> pd.DataFrame:
    """讀取景點資料表"""
    df = pd.read_csv(csv_path)
    return df


def filter_spots(df: pd.DataFrame, region: str = None, category: str = None, mood: str = None) -> pd.DataFrame:
    """
    依「地區」「類型」「心情關鍵字」篩選景點清單
    - region / category：完全比對（傳入 None 或 "不限" 代表不篩選）
    - mood：模糊比對「心情標籤」欄位（例如輸入"放鬆"，只要標籤中含有放鬆就符合）
    """
    result = df.copy()

    if region and region != "不限":
        result = result[result["地區"] == region]

    if category and category != "不限":
        result = result[result["類型"] == category]

    if mood:
        result = result[result["心情標籤"].str.contains(mood, na=False)]

    return result


if __name__ == "__main__":
    # 簡單自我測試
    df = load_spots("spots.csv")
    print(f"總共讀到 {len(df)} 筆景點資料")
    print(df.head())

    filtered = filter_spots(df, region="台北", mood="放鬆")
    print(f"\n篩選【台北 + 放鬆】後剩下 {len(filtered)} 筆：")
    print(filtered[["店名", "地區", "類型", "心情標籤"]])
