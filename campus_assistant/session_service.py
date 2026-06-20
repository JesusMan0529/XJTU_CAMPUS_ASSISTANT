"""会话持久化服务"""

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Dict, List, Optional


SessionData = Dict[str, Any]


class SessionService:
    """负责会话标识生成及 JSON 文件的增删改查"""

    def __init__(self, sessions_dir: Path):
        self.sessions_dir = Path(sessions_dir)

    @staticmethod
    def generate_session_name(now: Optional[datetime] = None) -> str:
        current_time = now or datetime.now()
        return current_time.strftime("%Y-%m-%d_%H-%M-%S")

    def save(
        self,
        session_name: str,
        role: str,
        style: str,
        messages: List[Dict[str, str]],
    ) -> None:
        if not session_name:
            return

        session_data = {
            "role": role,
            "style": style,
            "current_session": session_name,
            "messages": messages,
        }
        self.sessions_dir.mkdir(parents=True, exist_ok=True)
        session_file = self._session_file(session_name)
        with session_file.open("w", encoding="utf-8") as file:
            json.dump(session_data, file, ensure_ascii=False, indent=2)

    def list_sessions(self) -> List[str]:
        if not self.sessions_dir.exists():
            return []

        session_list = [
            file.stem
            for file in self.sessions_dir.iterdir()
            if file.is_file() and file.suffix == ".json"
        ]
        session_list.sort(reverse=True)
        return session_list

    def load(self, session_name: str) -> Optional[SessionData]:
        session_file = self._session_file(session_name)
        if not session_file.exists():
            return None

        with session_file.open("r", encoding="utf-8") as file:
            return json.load(file)

    def delete(self, session_name: str) -> bool:
        session_file = self._session_file(session_name)
        if not session_file.exists():
            return False

        session_file.unlink()
        return True

    def _session_file(self, session_name: str) -> Path:
        return self.sessions_dir / f"{session_name}.json"
