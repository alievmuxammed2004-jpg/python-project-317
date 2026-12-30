import os

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+asyncpg://postgres:postgres@localhost:5432/page_analyzer_test",
)
os.environ.setdefault("SECRET_KEY", "test-secret-key")