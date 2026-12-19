import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

# Only connect to a disposable database. Never use the application's DB settings.
for key, value in dict(DB_ADDR="127.0.0.1", DB_NAME="lab7_test", DB_PORT="5432",
                       DB_USER="tester", DB_PASSWORD="local_test").items():
    os.environ[key] = value

from user_backend.__main__ import app
from user_backend.db import session
from user_backend.models.base import Base
from user_backend.models.user import User


@pytest.fixture
def client(monkeypatch):
    if os.getenv("LAB7_POSTGRES") == "1":
        engine = session.engine
    else:
        engine = create_engine("sqlite://", poolclass=StaticPool,
                               connect_args={"check_same_thread": False})
    factory = sessionmaker(bind=engine)
    monkeypatch.setattr(session, "_session", factory)
    if engine.dialect.name == "postgresql":
        import uuid
        schema = "test_" + uuid.uuid4().hex
        with engine.begin() as conn:
            conn.exec_driver_sql(f"CREATE SCHEMA {schema}")
        engine = engine.execution_options(schema_translate_map={None: schema})
        factory.configure(bind=engine)
    Base.metadata.create_all(engine)
    try:
        with factory.begin() as db:
            db.add(User(name="Ivan Ivanov", age=21, male=True))
        with TestClient(app) as http:
            yield http
    finally:
        if engine.dialect.name == "postgresql":
            with engine.begin() as conn:
                conn.exec_driver_sql(f"DROP SCHEMA {schema} CASCADE")
        engine.dispose()
