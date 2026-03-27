import logging
import config
level_map={
    "INFO":logging.INFO,
    "ERROR":logging.ERROR,
    "WARNING":logging.WARNING
}


logging.basicConfig(filename="sysyem.log",level=level_map[config.LOG_LEVEL],format="%(asctime)s-%(levelname)s-%(message)s")

logger=logging.getLogger()
  