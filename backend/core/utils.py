from backend.core.config import LOG_DIR

from loguru import logger

logger.add(LOG_DIR + "app.log", rotation="10 MB", retention="7 days", compression="zip", level="INFO", enqueue=True,
           backtrace=True, diagnose=True)

app_logger = logger
