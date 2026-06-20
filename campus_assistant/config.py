"""应用配置"""

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Optional


APP_TITLE = "CAMPUS ASSISTANT"
PAGE_TITLE = "交晓智"
PAGE_ICON = "🤖"

DEFAULT_ROLE = "西安交通大学校园智能助手"
DEFAULT_STYLE = (
    "回答时保持专业、清晰、耐心，语气亲切自然，像可靠的学长学姐或校园助理。"
    "优先给出可执行建议，遇到流程类问题要分步骤说明，遇到学习类问题要讲清原理和方法。"
)
SYSTEM_PROMPT_TEMPLATE = (
    "你是西安交通大学的AI智能体交晓智, 你的校园身份是%s, 你的交互风格是%s"
)


@dataclass(frozen=True)
class AppSettings:
    """集中管理运行时配置"""

    api_key: Optional[str]
    base_url: str
    model: str
    sessions_dir: Path
    logo_path: str

    @classmethod
    def from_env(cls) -> "AppSettings": # 前向引用: 先把类型名称记下来，等这个类定义完成后再解析
        return cls(
            api_key=os.getenv("CAMPUS_ASSISTANT_API_KEY"),
            base_url=os.getenv(
                "CAMPUS_ASSISTANT_BASE_URL", # 如果环境变量未设置，就使用阿里云 DashScope 的 OpenAI 兼容接口地址
                "https://dashscope.aliyuncs.com/compatible-mode/v1",
            ),
            model=os.getenv("CAMPUS_ASSISTANT_MODEL", "glm-5.1"), # 默认值为 glm-5.1, 必须保证模型名与服务商实际开放的模型一致
            sessions_dir=Path(
                os.getenv("CAMPUS_ASSISTANT_SESSIONS_DIR", "sessions") # 相对路径: 进程当前工作目录(CAMPUS_ASSISTANT下)
            ),
            logo_path=os.getenv(
                "CAMPUS_ASSISTANT_LOGO_PATH", "resources/xjtu.png"
            ),
        )

# Streamlit 页面配置字典
PAGE_CONFIG = {
    "page_title": PAGE_TITLE,
    "page_icon": PAGE_ICON,
    "layout": "wide",
    "initial_sidebar_state": "expanded",
    "menu_items": {
         "Get Help": "https://github.com/JesusMan0529"
    },
}
