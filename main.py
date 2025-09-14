import asyncio

class EventBus:
    def __init__(self):
        self.listeners = {}

    def on(self, event_name, callback):
        if event_name not in self.listeners:
            self.listeners[event_name] = []
        self.listeners[event_name].append(callback)

    async def emit(self, event_name, *args, **kwargs):
        if event_name in self.listeners:
            await asyncio.gather(*(cb(*args, **kwargs) for cb in self.listeners[event_name]))

# Chat Example
bus = EventBus()

async def on_message(user, msg):
    await asyncio.sleep(0.5)  # simulate delay
    print(f"[{user}] says: {msg}")

bus.on("chat_message", on_message)

async def main():
    await bus.emit("chat_message", "Alice", "Hello!")
    await bus.emit("chat_message", "Bob", "Hey Alice!")
    await bus.emit("chat_message", "Charlie", "Hi everyone 👋")

asyncio.run(main())
