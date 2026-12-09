from user_backend.db.session import engine
from user_backend.models.base import Base
from user_backend.models import user as _user  # noqa: F401


def initdb():
    Base.metadata.create_all(engine)
