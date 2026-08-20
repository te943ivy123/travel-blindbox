"""
map_viewer.py
用 folium 把景點畫在地圖上，並把「抽到的那個景點」用不同顏色標出來。
"""
import pandas as pd
import folium

TAIPEI_CENTER = [25.0330, 121.5654]


def create_map(df: pd.DataFrame, highlight_name: str = None, output_path: str = "map.html") -> str:
    """
    產生互動地圖 html 檔
    - df：要標記的景點清單
    - highlight_name：要特別標紅色星星的景點名稱（通常是盲盒抽到的那個）
    - output_path：輸出的 html 檔路徑
    """
    if df.empty:
        center = TAIPEI_CENTER
    else:
        center = [df["緯度"].mean(), df["經度"].mean()]

    m = folium.Map(location=center, zoom_start=8, tiles="OpenStreetMap")

    for _, row in df.iterrows():
        is_highlight = highlight_name is not None and row["店名"] == highlight_name
        color = "red" if is_highlight else "blue"
        icon = "star" if is_highlight else "info-sign"

        popup_html = (
            f"<b>{row['店名']}</b><br>"
            f"{row['地區']} / {row['類型']}<br>"
            f"{row.get('備註', '')}"
        )

        folium.Marker(
            location=[row["緯度"], row["經度"]],
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=row["店名"],
            icon=folium.Icon(color=color, icon=icon),
        ).add_to(m)

    m.save(output_path)
    return output_path


if __name__ == "__main__":
    from data_loader import load_spots

    df = load_spots("spots.csv")
    path = create_map(df, highlight_name="象山親山步道", output_path="demo_map.html")
    print(f"地圖已產生：{path}（直接用瀏覽器打開即可看到互動地圖）")
