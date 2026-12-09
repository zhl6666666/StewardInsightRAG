from app.shared.runtime.logger import logger
# from loguru import logger -> remove ->add/add->logger

logger.debug("This is a debug message")
logger.info("This is a info message")
logger.warning("This is a warning message")
logger.error("This is a error message")
try :
    1/0
except ZeroDivisionError as e:
    logger.exception(f"This is a exception message{e}")

