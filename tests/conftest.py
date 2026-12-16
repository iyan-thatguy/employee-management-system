import os
from pathlib import Path

TEST_DB = Path(__file__).parent / "test_employees.db"

if TEST_DB.exists():
    TEST_DB.unlink()

os.environ["DATABASE_PATH"] = str(TEST_DB)