import redis
import time

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

print("waiting for the messages to comes")

while(True):
    message = r.blpop("myqueu",timeout=0) 
    """BLPOP waits for a message if the queue is empty"""
    if message :
        print("full message is ---- ",message)
        queuename ,data = message
        print(" data : ", data)
        print(" queuename : ", queuename)