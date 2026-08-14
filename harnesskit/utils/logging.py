"""Logging helpers. Zero-dependency, honours HK_LOG_LEVEL / HK_LOG_FORMAT."""
import logging
import os
import sys

_FMT = "%(asctime)s %(levelname)-7s [%(name)s] %(message)s"


def get_logger(name: str = "harnesskit") -> logging.Logger:
    return logging.getLogger(name)


def setup_logging(level: str | None = None, fmt: str | None = None) -> logging.Logger:
    lvl = (level or os.getenv("HK_LOG_LEVEL", "INFO")).upper()
    logging.basicConfig(
        level=getattr(logging, lvl, logging.INFO),
        format=fmt or os.getenv("HK_LOG_FORMAT", _FMT),
        stream=sys.stderr,
    )
    return get_logger()


log = get_logger()
