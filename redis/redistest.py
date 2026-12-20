import redis
import time

r = redis.Redis(
    host="redis-12759.c8.us-east-1-4.ec2.cloud.redislabs.com",
    port=12759,
    db=0,
    decode_responses=True
)



print(r.ping())

r.set("farmer", "jhon")
r.set("home","canada")
r.set("evictme" ,100 , ex=10)


print(r.get("evictme"))
print(r.get("evictme"))

time.sleep(60)
print(r.get("evictme"))


print(r.get("farmer"))

