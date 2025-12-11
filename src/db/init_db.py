from src.db.database import Base, engine
from src.db import models  # noqa: F401  (needed so SQLAlchemy sees the models)


def init_db():
    print("Creating tables in SQLite database...")
    Base.metadata.create_all(bind=engine)
    print("Done.")


if __name__ == "__main__":
    init_db()
