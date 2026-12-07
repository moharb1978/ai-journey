import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logging.debug("This will not show")
logging.info("Program started")
logging.warning("Disk space is low")
logging.error("Something failed")