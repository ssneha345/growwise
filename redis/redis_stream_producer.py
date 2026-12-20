import redis
import time

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

message_id = r.xadd("my_message_stream",
                    {
                        "name":"sneha",
                        "action": "working"
                    })

print("message published is ",message_id)