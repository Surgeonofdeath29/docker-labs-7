
import importlib
import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_ADDR", "localhost")
os.environ.setdefault("DB_NAME", "test_db")

from user_backend.__main__ import app  # noqa: E402
from user_backend.db.session import Database as RealDatabase  # noqa: E402
from user_backend.models.base import Base  # noqa: E402

user_router = importlib.import_module("user_backend.routers.user")


@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    db_url = f"sqlite:///{db_path}"

    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    engine.dispose()

    monkeypatch.setattr(
        user_router,
        "Database",
        lambda: RealDatabase(db_url),
    )

    with TestClient(app) as test_client:
        yield test_client
