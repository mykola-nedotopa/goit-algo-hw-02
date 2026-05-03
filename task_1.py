from queue import Queue


request_queue = Queue()
request_id = 0


def generate_request():
    global request_id

    request_id += 1
    request = {
        "id": request_id,
        "description": f"Request #{request_id}"
    }

    request_queue.put(request)
    print(f"Створено заявку: {request}")


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Оброблено заявку: {request}")
    else:
        print("Черга порожня, заявок для обробки немає.")


def main():
    generate_request()
    generate_request()
    generate_request()

    process_request()
    process_request()
    process_request()
    process_request()


if __name__ == "__main__":
    main()
