"""Main Streamlit entry point for MedPredict AI."""

from __future__ import annotations

import streamlit as st

from components.layout import load_custom_css, render_sidebar
from utils.constants import NAV_ITEMS, PROJECT_NAME, PROJECT_TITLE


st.set_page_config(
    page_title=f"{PROJECT_NAME} | {PROJECT_TITLE}",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_custom_css()

pages_map = {
    item["key"]: st.Page(
        item["page_path"],
        title=f"{PROJECT_NAME} — {item['label']}",
        url_path=item["key"].replace("_", "-"),
        default=(item["key"] == "home"),
    )
    for item in NAV_ITEMS
}

st.session_state["pages_map"] = pages_map

pg = st.navigation(list(pages_map.values()), position="hidden")

url_to_key = {item["key"].replace("_", "-"): item["key"] for item in NAV_ITEMS}
active_key = url_to_key.get(pg.url_path, "home")

render_sidebar(pages_map, active_key)
pg.run()
