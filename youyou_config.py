"""Read settings when needed. Nothing in this module contacts a service."""
import os
from dataclasses import dataclass
from pathlib import Path


class ConfigError(ValueError):
    pass


def _value(name: str) -> str:
    raw = os.environ.get(name, "")
    if any(ch in raw for ch in "\r\n\0"):
        raise ConfigError(f"{name} 不能换行")
    return raw.strip()


def _required(name: str) -> str:
    value = _value(name)
    if not value:
        raise ConfigError(f"请设置 {name}")
    return value


def yy_token() -> str:
    token = _required("YY_TOKEN")
    if token.lower() == "bearer":
        raise ConfigError("YY_TOKEN 缺少内容")
    if token.lower().startswith("bearer "):
        token = token[7:].strip()
    if any(c.isspace() for c in token):
        raise ConfigError("请检查 YY_TOKEN 中的空格")
    return token


def buff_cookie() -> str:
    return _required("BUFF_COOKIE")


def database_url() -> str:
    default = Path(__file__).resolve().with_name("youyou.sqlite3")
    return _value("YY_DATABASE_URL") or f"sqlite:///{default.as_posix()}"


@dataclass(frozen=True, repr=False)
class Mail:
    host: str
    port: int
    user: str
    password: str
    recipient: str


def mail_settings() -> Mail | None:
    names = ("YY_SMTP_HOST", "YY_SMTP_USER", "YY_SMTP_PASSWORD", "YY_MAIL_TO")
    if not any(_value(name) for name in names):
        return None
    host, user, password, recipient = map(_required, names)
    raw = _value("YY_SMTP_PORT") or "465"
    if not raw.isascii() or not raw.isdecimal() or len(raw) > 5 or not 1 <= int(raw) <= 65535:
        raise ConfigError("YY_SMTP_PORT 应在 1 到 65535 之间")
    return Mail(host, int(raw), user, password, recipient)
