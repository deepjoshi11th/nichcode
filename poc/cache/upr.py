from upstash_redis import Redis

redis = Redis(url="https://included-akita-210780.upstash.io", token="gQAAAAAAAzdcAAIgcDEyZGE5OGU1MWUxYWQ0ZWM1YTI1MTc3ZDM5YzI5ZGY2YQ")

redis.set("foo", "bar")
value = redis.get("foo")
print(value)