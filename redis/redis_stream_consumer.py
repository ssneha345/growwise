import redis
import time

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
)

STREAM = "my_message_stream"
GROUP = "message_group"
CONSUMER = "worker_1"

try:
    r.xgroup_create(
        STREAM,
        GROUP,
        id="0",
        mkstream=True
    )
except redis.exceptions.ResponseError as e:
    print(e)

while True:
    messages = r.xreadgroup(
        GROUP,
        CONSUMER,
        {STREAM: ">"},
        count=1,
        block=5000
    )

    for stream_name, entries in messages:
        for message_id, data in entries:

            print("Received:", data)

            try:
                # Process farming request
                print("Processing name:", data["name"])
                print("Processing action:", data["action"])

                # Acknowledge only after successful processing
                r.xack(STREAM, GROUP, message_id)

                print("Completed:", message_id)

            except Exception as e:
                print("Processing failed:", e)

