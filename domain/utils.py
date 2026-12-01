import logging
import time
from contextlib import contextmanager
from functools import wraps


def audit(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        logging.info(f"{func.__name__} called")
        return await func(*args, **kwargs)

    return wrapper


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        logging.info(f"{label} took {time.perf_counter() - start:.1f}s")