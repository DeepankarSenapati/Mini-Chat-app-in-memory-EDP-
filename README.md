# Event-Driven Programming (EDP) - Mini Chat App Tutorial

## Table of Contents
1. [What is Event-Driven Programming?](#what-is-event-driven-programming)
2. [Key Concepts](#key-concepts)
3. [Code Explanation - Line by Line](#code-explanation---line-by-line)
4. [How the Program Works](#how-the-program-works)
5. [Benefits of Event-Driven Programming](#benefits-of-event-driven-programming)
6. [Real-World Applications](#real-world-applications)
7. [Running the Code](#running-the-code)

## What is Event-Driven Programming?

Event-Driven Programming (EDP) is a programming paradigm where the flow of the program is determined by events such as user actions (mouse clicks, key presses), sensor outputs, or messages from other programs/threads. Instead of following a linear execution path, the program responds to events as they occur.

### Key Characteristics:
- **Asynchronous**: Events can happen at any time
- **Reactive**: The program reacts to events rather than controlling the flow
- **Decoupled**: Components don't need to know about each other directly
- **Scalable**: Easy to add new event handlers without modifying existing code

## Key Concepts

### 1. Events
Events are occurrences that happen in the system that the program needs to respond to. Examples:
- User clicks a button
- A message is received
- A file is uploaded
- A timer expires

### 2. Event Bus/Event System
An event bus is a communication mechanism that allows different parts of an application to communicate without being directly coupled. It acts as a central hub for events.

### 3. Event Handlers/Listeners
Functions or methods that are executed when specific events occur. They "listen" for events and respond accordingly.

### 4. Event Emitters
Components that generate and send events to the event system.

## Code Explanation - Line by Line

Let's break down your mini chat app code:

### Import Statement
```python
import asyncio
```
**Line 1**: Imports Python's `asyncio` library, which provides support for writing concurrent code using async/await syntax. This is essential for handling asynchronous events.

### EventBus Class Definition
```python
class EventBus:
    def __init__(self):
        self.listeners = {}
```
**Lines 3-5**: 
- **Line 3**: Defines the `EventBus` class - the heart of our event-driven system
- **Line 4**: Constructor method that runs when a new EventBus instance is created
- **Line 5**: Initializes an empty dictionary to store event listeners. The structure will be: `{"event_name": [callback1, callback2, ...]}`

### Event Registration Method
```python
def on(self, event_name, callback):
    if event_name not in self.listeners:
        self.listeners[event_name] = []
    self.listeners[event_name].append(callback)
```
**Lines 7-10**:
- **Line 7**: Defines the `on` method for registering event listeners
- **Line 8**: Checks if the event name already exists in our listeners dictionary
- **Line 9**: If the event doesn't exist, creates a new empty list for it
- **Line 10**: Adds the callback function to the list of listeners for this event

### Event Emission Method
```python
async def emit(self, event_name, *args, **kwargs):
    if event_name in self.listeners:
        await asyncio.gather(*(cb(*args, **kwargs) for cb in self.listeners[event_name]))
```
**Lines 12-14**:
- **Line 12**: Defines an async method `emit` that triggers events
- **Line 13**: Checks if there are any listeners registered for this event
- **Line 14**: Uses `asyncio.gather()` to run all registered callbacks concurrently. The `*` unpacks the generator expression that creates callback calls with the provided arguments

### Event Bus Instance Creation
```python
bus = EventBus()
```
**Line 17**: Creates a global instance of our EventBus class that will be used throughout the application.

### Message Handler Function
```python
async def on_message(user, msg):
    await asyncio.sleep(0.5)  # simulate delay
    print(f"[{user}] says: {msg}")
```
**Lines 19-21**:
- **Line 19**: Defines an async function that will handle chat messages
- **Line 20**: Simulates network delay or processing time (0.5 seconds)
- **Line 21**: Prints the formatted message to the console

### Event Listener Registration
```python
bus.on("chat_message", on_message)
```
**Line 23**: Registers the `on_message` function as a listener for the "chat_message" event.

### Main Function
```python
async def main():
    await bus.emit("chat_message", "Alice", "Hello!")
    await bus.emit("chat_message", "Bob", "Hey Alice!")
    await bus.emit("chat_message", "Charlie", "Hi everyone 👋")
```
**Lines 25-28**:
- **Line 25**: Defines the main async function
- **Lines 26-28**: Emit three different chat messages with different users and content

### Program Execution
```python
asyncio.run(main())
```
**Line 30**: Runs the main function using asyncio's event loop, which handles all the asynchronous operations.

## How the Program Works

### Step-by-Step Execution Flow:

1. **Initialization**: 
   - EventBus instance is created with an empty listeners dictionary
   - `on_message` function is registered as a listener for "chat_message" events

2. **Event Emission**:
   - `main()` function calls `bus.emit("chat_message", "Alice", "Hello!")`
   - EventBus looks up "chat_message" in its listeners dictionary
   - Finds the `on_message` callback function
   - Executes `on_message("Alice", "Hello!")` asynchronously

3. **Message Processing**:
   - `on_message` function receives the user and message parameters
   - Waits for 0.5 seconds (simulating processing time)
   - Prints the formatted message to console

4. **Concurrent Execution**:
   - All three messages are emitted in sequence
   - Each message processing happens concurrently due to `asyncio.gather()`
   - Messages appear in the console after their respective delays

### Expected Output:
```
[Alice] says: Hello!
[Bob] says: Hey Alice!
[Charlie] says: Hi everyone 👋
```

## Benefits of Event-Driven Programming

### 1. **Loose Coupling**
- Components don't need direct references to each other
- Easy to modify or replace components without affecting others

### 2. **Scalability**
- Easy to add new event types and handlers
- Can handle multiple events simultaneously

### 3. **Maintainability**
- Clear separation of concerns
- Easy to debug and test individual components

### 4. **Flexibility**
- Can easily add/remove event listeners at runtime
- Supports multiple listeners for the same event

### 5. **Asynchronous Processing**
- Non-blocking operations
- Better resource utilization
- Improved user experience

## Real-World Applications

### 1. **Web Applications**
- User interactions (clicks, form submissions)
- API responses
- WebSocket connections

### 2. **Desktop Applications**
- GUI events (button clicks, window resizing)
- File system changes
- Timer events

### 3. **Game Development**
- Player actions (movement, attacks)
- Collision detection
- Game state changes

### 4. **IoT Systems**
- Sensor data
- Device status changes
- Network events

### 5. **Microservices**
- Service-to-service communication
- Message queues
- Event sourcing

## Running the Code

To run this mini chat app:

1. **Prerequisites**: Python 3.7+ (for asyncio support)
2. **Command**: `python main.py`
3. **Expected Behavior**: 
   - Program will run for about 1.5 seconds (3 messages × 0.5s delay)
   - Messages will appear in the console as they're processed
   - All messages process concurrently, so they might not appear in exact order

### Extending the Code

You can easily extend this example by:
- Adding more event types (user_joined, user_left, etc.)
- Adding multiple listeners for the same event
- Implementing error handling
- Adding event filtering or middleware
- Creating a more sophisticated chat interface

This simple example demonstrates the core concepts of Event-Driven Programming and provides a foundation for building more complex event-driven applications.
