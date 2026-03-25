import logging
import sys

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
        level=logging.WARN,
        stream=sys.stderr,
    )
    logger.info("starting")
    print("Hello, world!")


if __name__ == "__main__":
    main()
