import logging

from repofix.config import Settings
from repofix.logging_config import setup_logging

logger = logging.getLogger(__name__)


def main() -> None:
    settings = Settings()
    setup_logging(settings.log_level)

    logger.info("RepoFix Agent started.")
    logger.debug("Maximum steps: %d", settings.max_steps)

    print("RepoFix Agent is ready.")


if __name__ == "__main__":
    main()
