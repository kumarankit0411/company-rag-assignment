"""Role-based access helpers for chunk metadata."""
from __future__ import annotations

from config import DEFAULT_ALLOWED_ROLES, VALID_ROLES


def normalize_allowed_roles(raw: list[str] | None) -> list[str]:
    if not raw:
        return list(DEFAULT_ALLOWED_ROLES)
    return [r.strip().lower() for r in raw if r.strip()]


def role_may_access(allowed_roles: list[str], user_role: str) -> bool:
    user_role = user_role.strip().lower()
    if user_role not in VALID_ROLES:
        return False
    if user_role == "executive":
        return True
    allowed = normalize_allowed_roles(allowed_roles)
    return user_role in allowed


def access_filter_for_role(user_role: str) -> dict:
    """Metadata filter passed to Chroma — executive skips filter (sees all)."""
    user_role = user_role.strip().lower()
    if user_role == "executive":
        return {}
    return {"allowed_roles_contains": user_role}