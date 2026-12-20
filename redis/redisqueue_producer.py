import redis
import time

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

messages =["this is message 9",
           "this is message 10",
           "this is message 11",
           "this is message 12"]

time.sleep(10)

for message in messages:
    r.rpush("myqueu",message)
    print("produced message",message)
    time.sleep(2)