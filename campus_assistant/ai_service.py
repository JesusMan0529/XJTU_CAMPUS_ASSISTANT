"""大模型访问服务"""

from typing import Any, Dict, Iterable, Iterator, List

from .config import AppSettings, SYSTEM_PROMPT_TEMPLATE


class AiChatService:
    """封装 OpenAI 兼容接口及流式响应解析"""

    def __init__(self, settings: AppSettings, client: Any = None):
        self.settings = settings
        self.client = client or self._create_client()

    def _create_client(self) -> Any:
        from openai import OpenAI

        return OpenAI(
            api_key=self.settings.api_key,
            base_url=self.settings.base_url,
        )

    @staticmethod
    def build_messages(
        role: str,
        style: str,
        history: List[Dict[str, str]],
    ) -> List[Dict[str, str]]:
        system_prompt = SYSTEM_PROMPT_TEMPLATE % (role, style)
        return [{"role": "system", "content": system_prompt}, *history]

    def stream_reply(
        self,
        role: str,
        style: str,
        history: List[Dict[str, str]],
        enable_thinking: bool = False,
    ) -> Iterator[str]:
        response: Iterable[Any] = self.client.chat.completions.create(
            model=self.settings.model,
            messages=self.build_messages(role, style, history),
            extra_body={"enable_thinking": enable_thinking},
            stream=True,
            stream_options={"include_usage": False},
        )

        for chunk in response:
            content = chunk.choices[0].delta.content
            if content is not None:
                yield content
