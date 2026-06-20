"""应用装配入口"""

from .ai_service import AiChatService
from .config import AppSettings, PAGE_CONFIG
from .session_service import SessionService
from .ui import render_app


def main() -> None:
    import streamlit as st

    settings = AppSettings.from_env()
    st.set_page_config(**PAGE_CONFIG) # 字典关键字参数解包

    session_service = SessionService(settings.sessions_dir)
    ai_service = AiChatService(settings)
    render_app(st, settings, session_service, ai_service)
