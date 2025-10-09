import logging
from logging import Logger as PythonLogger
from functools import wraps

class Logger:
    def __init__(self):
        self.__logger:PythonLogger = logging.getLogger("MyApplication")
        formatter ='%(asctime)s - %(name)s - %(message)s : %(filename)s :: %(funcName)s \t %(lineno)d'
        logging.basicConfig(filename="my_app.log", level=logging.DEBUG, format=formatter)

    def __new__(cls):
        if not hasattr(cls, 'instance'):
            cls.instance = super(Logger, cls).__new__(cls)
            print("new instance")
        return cls.instance
    
    def get_logger(self) -> PythonLogger:
        return self.__logger
    
def enable_logging(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        Logger().get_logger().info(f"begin: {func.__name__}")
        try:
            result = func(*args, **kwargs)
        except Exception as ex:
            Logger().get_logger().error(ex, exc_info=True)
            raise ex
        Logger().get_logger().info(f"end: {func.__name__}")
        return result
    return wrapper   