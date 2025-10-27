import aiofiles
from backend.core.config import JSON_DIR
from backend.core.utils import app_logger


async def read_file(filename: str) -> str:
    try:
        file_path: str = JSON_DIR + filename
        async with aiofiles.open(file_path, "r") as f:
            data = await f.read()
        app_logger.info(f"Successfully read file data from {filename}")
        return data

    except Exception as e:
        app_logger.exception(f"Failed to read data from file {filename} || {e}")
        return ""


async def save_to_file(filename: str, html_data: str) -> None:
    try:
        file_path: str = JSON_DIR + filename
        async with aiofiles.open(file_path, "w") as f:
            await f.write(html_data)
        app_logger.info(f"Successfully save html data to {filename}")
        return None

    except Exception as e:
        app_logger.exception(f"Failed to write data into file {filename} || {e}")
        return None
