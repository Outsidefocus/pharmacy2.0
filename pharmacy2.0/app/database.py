from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from app.core.config import settings
import logging

logging = logging.getLogger(__name__)

# create async engine
engine = create_async_engine(
  settings.SQLALCHEMY_DATABASE_URI,
  echo=True,
  future=True,
  max_overflow=30,
  pool_size= 20
  )

async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

async def get_db():
  """
  Dependency for getting async database session
  :return AsyncSession
  """
  async with async_session() as session:
      try:
        yield session
        await session.commit()
      except Exception:
        await session.rollback()
        raise
      finally:
        await session.close()



SYNC_DATABASE_URL = settings.DATABASE_URL.replace("asyncpg", "psycopg2")
sync_engine = create_async_engine(SYNC_DATABASE_URL, echo=True)
SyncSession = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)

def init_db():
  """Initialize the database"""

Base.metadata.create_all(sync_engine)
logging.info("Database initialized")