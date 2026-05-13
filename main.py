import logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

def create_event(name):
    logger.info(f"Creating event: {name}")
    return name