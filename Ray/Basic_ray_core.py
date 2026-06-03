import ray

ray.init()


#task
@ray.remote
def process_chunk(data):
    return sum(data)

#actor
@ray.remote
class MetricsTracker:
    def __init__(self):
        self.total=0
    
    def add(self, val):
        self.total += val
        return self.total


#object

futures = []

for chunk in data_chunk:
    futures.append(process_chunk.remote(chunk))