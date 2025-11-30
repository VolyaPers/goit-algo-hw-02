from queue import Queue

q = Queue()

def generate_request(request):
    q.put(f'Request_{request}')
    print(f"Request_{request} is added to the queue")
    return q

def process_request(queue):
    if not queue.empty():
        queue.get()
        print(f"Request is deleted")
    else:
        print("The queue is empty")


requests_amount = 5
for i in range(requests_amount):
      q = generate_request(i)
print(q.queue) #show the request
for i in range(requests_amount):
    process_request(q)
