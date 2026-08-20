"""
app.py
隨存隨走：IG收藏景點地圖庫 —— Streamlit 互動介面
執行方式：streamlit run app.py
"""
import streamlit as st
import streamlit.components.v1 as components

from data_loader import load_spots, filter_spots
from blind_box import draw_one
from map_viewer import create_map

st.set_page_config(page_title="隨存隨走：IG收藏景點地圖庫", page_icon="🎒", layout="centered")

st.title("🎒 隨存隨走：IG收藏景點地圖庫")
st.caption("把亂七八糟收藏的 IG 景點結構化，懶得規劃就一鍵盲盒抽出今天要去哪！")

df = load_spots("spots.csv")

col1, col2, col3 = st.columns(3)
with col1:
    region = st.selectbox("地區", ["不限"] + sorted(df["地區"].unique().tolist()))
with col2:
    category = st.selectbox("類型", ["不限"] + sorted(df["類型"].unique().tolist()))
with col3:
    mood = st.text_input("心情關鍵字", placeholder="例如：放鬆、拍照")

filtered = filter_spots(df, region=region, category=category, mood=mood if mood else None)
st.write(f"目前符合條件的收藏景點共 **{len(filtered)}** 筆")

if st.button("🎲 抽籤決定去哪玩！", type="primary"):
    pick = draw_one(filtered)
    if pick is None:
        st.warning("這個條件下沒有收藏景點，換個條件再抽一次吧！")
    else:
        st.success(f"這次盲盒抽到：**{pick['店名']}**（{pick['地區']} / {pick['類型']}）")
        st.write(f"📝 {pick['備註']}")

        map_path = create_map(filtered, highlight_name=pick["店名"])
        with open(map_path, "r", encoding="utf-8") as f:
            components.html(f.read(), height=480)

with st.expander("📋 查看所有收藏景點清單"):
    st.dataframe(df, use_container_width=True)
