import queue

# Створити чергу заявок
q = queue.Queue()

def generate_request(thing):
    # Створити нову заявку та додати до черги
    q.put(thing)
    print(f"Request '{thing}' added to queue.")

def process_request():
    # Обробити заявку з черги
    if not q.empty():
        request = q.get()
        print(f"Processing request: {request}")
    else:
        print("Queue is empty. No requests to process.")

# Головний цикл програми
while True:
    user_input = input("Write your request (or 'exit' to quit): ").strip()
    if user_input.lower() == 'exit':
        print("Exiting program.")
        break
    generate_request(user_input)
    process_request()
