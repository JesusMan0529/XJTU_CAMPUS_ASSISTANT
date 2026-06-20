"""Streamlit 页面及交互编排"""

from typing import Any

from .config import APP_TITLE, DEFAULT_ROLE, DEFAULT_STYLE


LOGO_STYLE = """
<style>
[data-testid="stSidebarLogo"] {
    height: 2.8rem !important;
    max-height: 2.8rem !important;
    width: auto !important;
}

section[data-testid="stSidebar"]
div[data-testid="stElementContainer"]:has(#thinking-mode-anchor) {
    display: none;
}

section[data-testid="stSidebar"]
div[data-testid="stElementContainer"]:has(#thinking-mode-anchor)
+ div[data-testid="stElementContainer"] {
    position: absolute;
    bottom: 1.25rem;
    left: 1.5rem;
    right: 1.5rem;
    width: auto;
    box-sizing: border-box;
    z-index: 1000;
    padding: 0.75rem 1rem;
    border: 1px solid rgba(49, 51, 63, 0.16);
    border-radius: 0.75rem;
    background: rgba(255, 255, 255, 0.92);
    backdrop-filter: blur(8px);
}
</style>
"""


def initialize_session_state(st: Any, session_service: Any) -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "role" not in st.session_state:
        st.session_state.role = DEFAULT_ROLE
    if "style" not in st.session_state:
        st.session_state.style = DEFAULT_STYLE
    if "enable_thinking" not in st.session_state:
        st.session_state.enable_thinking = False
    if "current_session" not in st.session_state:
        st.session_state.current_session = (
            session_service.generate_session_name()
        )


def load_session(st: Any, session_service: Any, session_name: str) -> None:
    try:
        session_data = session_service.load(session_name)
        if session_data is None:
            return

        st.session_state.messages = session_data["messages"]
        st.session_state.role = session_data["role"]
        st.session_state.style = session_data["style"]
        st.session_state.current_session = session_name
    except Exception:
        st.error("加载会话失败!")


def delete_session(st: Any, session_service: Any, session_name: str) -> None:
    try:
        deleted = session_service.delete(session_name)
        if deleted and session_name == st.session_state.current_session:
            st.session_state.messages = []
            st.session_state.current_session = (
                session_service.generate_session_name()
            )
            st.session_state.role = DEFAULT_ROLE
            st.session_state.style = DEFAULT_STYLE
    except Exception:
        st.error("删除会话失败!")


def render_sidebar(st: Any, session_service: Any) -> None:
    with st.sidebar:
        st.subheader("AI控制面板")

        if st.button("新建会话", width="stretch", icon="✒️"):
            if st.session_state.messages:
                st.session_state.messages = []
                st.session_state.current_session = (
                    session_service.generate_session_name()
                )
                st.session_state.role = DEFAULT_ROLE
                st.session_state.style = DEFAULT_STYLE
                st.rerun()

        st.write("**会话历史**")
        for session_name in session_service.list_sessions():
            col1, col2 = st.columns([4, 1])
            with col1:
                if st.button(
                    session_name,
                    width="stretch",
                    icon="📃",
                    key=f"load_{session_name}",
                    type=(
                        "primary"
                        if session_name == st.session_state.current_session
                        else "secondary"
                    ),
                ):
                    load_session(st, session_service, session_name)
                    st.rerun()

            with col2:
                if st.button(
                    "",
                    width="stretch",
                    icon="❌",
                    key=f"delete_{session_name}",
                ):
                    delete_session(st, session_service, session_name)
                    st.rerun()

        st.divider()
        st.subheader("个性化")

        role = st.text_input(
            "校园身份",
            placeholder="请定制我的校园身份",
            value=st.session_state.role,
        )
        if role:
            st.session_state.role = role

        style = st.text_area(
            "交互风格",
            placeholder="请定制我的交互风格",
            value=st.session_state.style,
        )
        if style:
            st.session_state.style = style

        st.markdown(
            '<div id="thinking-mode-anchor"></div>',
            unsafe_allow_html=True,
        )

        st.toggle(
            "深度思考模式",
            key="enable_thinking",
            help="开启后，模型将在回答前进行更充分的推理。",
        )


def render_app(
    st: Any,
    settings: Any,
    session_service: Any,
    ai_service: Any,
) -> None:
    st.markdown(LOGO_STYLE, unsafe_allow_html=True)
    st.title(APP_TITLE)
    st.logo(settings.logo_path, size="large")

    initialize_session_state(st, session_service)

    st.write(f"会话:{st.session_state.current_session}")
    for message in st.session_state.messages:
        st.chat_message(message["role"]).write(message["content"])

    render_sidebar(st, session_service)

    prompt = st.chat_input("请输入您要问的问题")
    if not prompt:
        return

    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    response_message = st.empty()
    full_response = ""
    for content in ai_service.stream_reply(
        st.session_state.role,
        st.session_state.style,
        st.session_state.messages,
        enable_thinking=st.session_state.enable_thinking,
    ):
        full_response += content
        response_message.chat_message("assistant").write(full_response)

    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )
    session_service.save(
        st.session_state.current_session,
        st.session_state.role,
        st.session_state.style,
        st.session_state.messages,
    )
