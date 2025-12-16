"""
Application entry point.
"""

from core.config import settings
from core.logging import setup_logger

logger = setup_logger(__name__)


def main():
    logger.info(f"Starting {settings.APP_NAME} in {settings.ENV} environment")
    logger.info(f"API will run on port {settings.API_PORT}")


if __name__ == "__main__":
    main()
