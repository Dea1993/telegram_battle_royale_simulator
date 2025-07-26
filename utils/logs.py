import logging as _logging

logger = _logging.getLogger(__name__)
_logging.basicConfig(filename= 'battle_royale.log', encoding= 'utf-8', format='%(asctime)s - %(levelname)s - %(message)s', level= _logging.INFO)

def log_debug(txt):
  logger.debug(txt)

def log_info(txt):
  logger.info(txt)

def log_warning(txt):
  logger.warning(txt)

def log_error(txt):
  logger.error(txt)

def log_critical(txt):
  logger.critical(txt)
