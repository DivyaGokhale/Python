import logging

# Configuration
#logging.basicConfig(level=logging.INFO)
logging.basicConfig(filemode='a',filename='code.log',
                    format="%(asctime)s - %(levelname)s- %(message)s")
logging.info('Logging started')

logger=logging.getLogger(__name__)
logger.setLevel(logging.INFO)

'''
# Create a logger object
logger=logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

'''
'''
# logs are saved in code.log file using file handler
file_handler=logging.FileHandler('code.log')
logger.addHandler(file_handler)
'''

logger.debug('Debug log') # Detailed information

logger.debug('Use of exc_info',exc_info=1) # use exc_info to log messages with level other than error

logger.info('Information log ') # Confirmation that things are working as expected

logger.warning('Warning log') # Something unexpected happened but code is still working

logger.error('Error log') # Code is not able to perform a function

logger.critical('Critical log') # Serious error occured and code may stop running



