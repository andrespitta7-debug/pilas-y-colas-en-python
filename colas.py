#colas en python
#por método de listas
queue = []

# Enqueue
queue.append('A')
queue.append('B')
queue.append('C')
print("Queue: ", queue)

# Peek
frontElement = queue[0]
print("Peek: ", frontElement)

# Dequeue
poppedElement = queue.pop(0)
print("Dequeue: ", poppedElement)

print("Queue after Dequeue: ", queue)

# isEmpty
isEmpty = not bool(queue)
print("isEmpty: ", isEmpty)

# Size
print("Size: ", len(queue))


print("----------------------------")
#por método de clase
class Queue:
  def __init__(self):
    self.queue = []
    
  def enqueue(self, element):
    self.queue.append(element)

  def dequeue(self):
    if self.isEmpty():
      return "Queue is empty"
    return self.queue.pop(0)

  def peek(self):
    if self.isEmpty():
      return "Queue is empty"
    return self.queue[0]

  def isEmpty(self):
    return len(self.queue) == 0

  def size(self):
    return len(self.queue)

# Create a queue
myQueue = Queue()

myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')

print("Queue: ", myQueue.queue)
print("Peek: ", myQueue.peek())
print("Dequeue: ", myQueue.dequeue())
print("Queue after Dequeue: ", myQueue.queue)
print("isEmpty: ", myQueue.isEmpty())
print("Size: ", myQueue.size())


print("----------------------------")
#por método de linkedlist
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

class Queue:
  def __init__(self):
    self.front = None
    self.rear = None
    self.length = 0

  def enqueue(self, element):
    new_node = Node(element)
    if self.rear is None:
      self.front = self.rear = new_node
      self.length += 1
      return
    self.rear.next = new_node
    self.rear = new_node
    self.length += 1

  def dequeue(self):
    if self.isEmpty():
      return "Queue is empty"
    temp = self.front
    self.front = temp.next
    self.length -= 1
    if self.front is None:
      self.rear = None
    return temp.data

  def peek(self):
    if self.isEmpty():
      return "Queue is empty"
    return self.front.data

  def isEmpty(self):
    return self.length == 0

  def size(self):
    return self.length

  def printQueue(self):
    temp = self.front
    while temp:
      print(temp.data, end=" -> ")
      temp = temp.next
    print()

# Create a queue
myQueue = Queue()

myQueue.enqueue('A')
myQueue.enqueue('B')
myQueue.enqueue('C')

print("Queue: ", end="")
myQueue.printQueue()
print("Peek: ", myQueue.peek())
print("Dequeue: ", myQueue.dequeue())
print("Queue after Dequeue: ", end="")
myQueue.printQueue()
print("isEmpty: ", myQueue.isEmpty())
print("Size: ", myQueue.size())


print("----------------------------")
##


# =====================================================
# COLAS — Procesador de operaciones matemáticas
# Simula una fila de tareas aritméticas pendientes.
#
# ¿Por qué una cola?
# Porque las operaciones deben procesarse en el orden
# en que llegaron → FIFO. Igual que una fila de espera.
# =====================================================

from collections import deque   # deque es más eficiente que list para colas

cola = deque()

# Encolamos operaciones como tuplas (operador, num1, num2)
cola.append(('+', 10, 5))
cola.append(('-', 20, 3))
cola.append(('*', 4, 7))
cola.append(('/', 18, 6))

print("Operaciones en cola:", list(cola))
print()

# Procesamos cada operación en orden de llegada
while cola:
    operador, a, b = cola.popleft()     # sacamos siempre el primero (FIFO)

    if operador == '+':
        resultado = a + b
    elif operador == '-':
        resultado = a - b
    elif operador == '*':
        resultado = a * b
    elif operador == '/':
        resultado = a / b

    print(f"  Procesando: {a} {operador} {b} = {resultado}")
    print(f"  Cola restante: {list(cola)}")
    print()

print("Todas las operaciones procesadas.")