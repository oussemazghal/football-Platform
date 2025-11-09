import logging
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text
import asyncio
from contextlib import asynccontextmanager

logger = logging.getLogger(__name__)

# Global state
db_connected = False

# Update engine creation with explicit asyncpg driver
DATABASE_URL = "postgresql+asyncpg://postgres.ijlrpeshavgnwqnsubbu:BSrLq7s4IxdTQKea@aws-1-eu-north-1.pooler.supabase.com:5432/postgres"

engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=True,  # Activer les logs SQL pour debug
    connect_args={
        "ssl": "require",
        "server_settings": {"application_name": "FastAPI App"}
    }
)

async_session_factory = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
    class_=AsyncSession,
    autoflush=False,
    autocommit=False
)

@asynccontextmanager
async def get_db():
    session = async_session_factory()
    try:
        logger.info("🎯 Database session created")
        yield session
        await session.commit()
        logger.info("✅ Database session committed")
    except SQLAlchemyError as e:
        await session.rollback()
        logger.error(f"❌ Database error: {e}")
        raise
    finally:
        await session.close()
        logger.info("🔚 Database session closed")

async def check_db_connection() -> bool:
    global db_connected
    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
            db_connected = True
            logger.info("✅ Database connection successful")
            return True
    except Exception as e:
        db_connected = False
        logger.error(f"❌ Database connection check failed: {e}")
        return False

async def get_db_status():
    is_connected = await check_db_connection()
    return {
        "connected": is_connected,
        "engine_initialized": engine is not None
    }

async def init_db() -> None:
    global db_connected
    retry_count = 3
    retry_delay = 5
    
    for attempt in range(retry_count):
        try:
            if await check_db_connection():
                logger.info("🎯 Database connection successful")
                return
        except Exception as e:
            logger.warning(f"⚠️ Database connection attempt {attempt + 1} failed: {e}")
            if attempt < retry_count - 1:
                await asyncio.sleep(retry_delay)
    
    logger.warning("❌ All database connection attempts failed")

async def close_db() -> None:
    global db_connected
    if engine:
        await engine.dispose()
        db_connected = False
        logger.info("🔚 Database connections closed")