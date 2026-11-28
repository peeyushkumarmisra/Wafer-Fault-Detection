import os
import logging
from datetime import datetime

LogFile = f'{datetime.now().strftime("%d_%m_%Y_%H_%M_%S")}.log'
LogDir = os.path.join(os.getcwd(), 'logs')
os.makedirs(LogDir, exist_ok=True)
log_path = os.path.join(LogDir, LogFile)
logging.basicConfig(filename=log_path,
format='[%(asctime)s]%(lineno)d%(levelname)s-%(message)s', level=logging.INFO)
