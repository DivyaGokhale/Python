import logging
from memory_profiler import memory_usage,profile

logging.basicConfig(filemode='a',filename='log.log',
                    format="%(asctime)s - %(levelname)s - %(message)s" )

logger=logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# 4.
def log_decorator(fxn):
        def mfxn():
                fxn()
        return mfxn

@log_decorator
def score(marks,grade):
        marks=int(input("Enter marks: "))
        grade=input("Enter grade: ")
        print('Marks: ',marks,' Grade: ',grade)
        logger.info("First arg: %s",marks)
        logger.info("Second arg: %s",grade)

score(90,'A')

# 5. 
def memory_decorator(func):
        ''' Find the memory usage of the function '''
        @wraps(func)
        def mainfunc(*args,**kwargs):
                mem_usage=memory_usage(func,args,kwargs)
                return mem_usage
        return mainfunc

@memory_decorator
def mem_consumption():
        large_list=[1]*(10**5)
        return large_list

mem_consumption()


# 6. 
def log_demo(name,age):
        ''' Log the argument values 
        arguments: name of person, age of person '''
        if age<0:
                raise ValueError('Age cannot be negative ')
        else:
                logging.debug('Successful')
        logger.info('%s is the name argument',name)
        logger.info('%s is the age argument',age)
        
try:
        log_demo('Divya',21)
        log_demo('ABC',-2)
except ValueError as ve:
        logging.exception('%s',ve)

# 7. Custom Exception and logging 
file_handler=logging.FileHandler('log.log')
class InvalidTransactionError(Exception): 
        ''' Custom Exception Class '''
        print('Amount cannot be negative ')

def process_payment(tid,tamount):
        ''' Add amount to the balance if valid amount is specified 
        and log the transaction id '''
        balance=0
        if tamount<0:
                logging.error(f'{tid}',exc_info=1) # logs the error with tid
                raise InvalidTransactionError 
        else:
                balance+=tamount
                print('Payment Successful')
                print('Your balance: ',balance)

process_payment('T11',100)
# process_payment('T12',-100)
print(process_payment.__doc__)