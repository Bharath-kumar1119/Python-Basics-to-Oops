import logging

# Logging Setting which format you want the messages

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s-%(name)s-%(levelname)s-%(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("App1.log"),
        logging.StreamHandler()
    ]
)

## create a module 
logger = logging.getLogger("ArthemeticApp")

def add(a,b):
    result = a+b
    logger.debug(f"This is add function{a} + {b} = {result}")
    return result


def sub(a,b):
    result = a-b
    logger.debug(f"This is add function{a} - {b} = {result}")
    return result


def mul(a,b):
    result = a*b
    logger.debug(f"This is add function{a} * {b} = {result}")
    return result


def div(a,b):
    try: 
        result = a/b
        logger.debug(f"This is add function{a} / {b} = {result}")
        return result
    except ZeroDivisionError:
        logger.error("Division by Zero is not possible")
        return None

add(10,5)
sub(10,5)
mul(10,5)
div(10,5)
div(5,0)