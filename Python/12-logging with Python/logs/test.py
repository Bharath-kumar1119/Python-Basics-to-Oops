from logger import logging

def add(a,b):

    logging.debug("The Addition function will takes place")

    return a+b

add(5,4)
logging.debug("The Addition function is called")