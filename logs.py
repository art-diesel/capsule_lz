import pandas as pd 
from datetime import datetime
import uuid 
import getpass 

def logDecorator(func):
    def wrapper(*args,**kwargs):
        now = datetime.now()
        data = {
            'id' : str(uuid.uuid4()),
            'pc_username' : getpass.getuser(),
            'function_name' : func.__name__,
            'date' : f"{now.day:02}.{now.month:02}.{now.year:04}",
            'time' : f"{now.hour:02}:{now.minute:02}:{now.second:02}"
        }
        logData = pd.DataFrame([data])
        print(logData)
        logData.to_csv('logs.csv',mode = 'a',index = False)
        return func(*args, **kwargs)
    return wrapper
