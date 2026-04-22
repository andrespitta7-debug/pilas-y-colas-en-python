#filas en python
#lista de python
stack = []

stack.append('A')
stack.append('B')
stack.append('C')
print("Stack: ", stack)


topElement = stack[-1]
print ("Peek (o revisar): ",topElement)

poppedElement= stack.pop()
print("Pop (o quitar): ", poppedElement)

print("Stack después de Pop: ", stack)

isEmpty= not bool(stack)
print("isEmpty: ", isEmpty)

print ("Size (tamaño): ",len(stack))

print ("---------------------------------")

#por método (osea por clase)
class Stack:
  def __init__(self):
    self.stack = []

  def push(self, element):
    self.stack.append(element)

  def pop(self):
    if self.isEmpty():
      return "Stack is empty"
    return self.stack.pop()

  def peek(self):
    if self.isEmpty():
      return "Stack is empty"
    return self.stack[-1]

  def isEmpty(self):
    return len(self.stack) == 0

  def size(self):
    return len(self.stack)

# Create a stack
myStack = Stack()

myStack.push('A')
myStack.push('B')
myStack.push('C')

print("Stack: ", myStack.stack)
print("Pop: ", myStack.pop())
print("Stack after Pop: ", myStack.stack)
print("Peek: ", myStack.peek())
print("isEmpty: ", myStack.isEmpty())
print("Size: ", myStack.size())


print("----------------------------")

#método por listas enlazadas
class Node:
  def __init__(self, value):
    self.value = value
    self.next = None

class Stack:
  def __init__(self):
    self.head = None
    self.size = 0

  def push(self, value):
    new_node = Node(value)
    if self.head:
      new_node.next = self.head
    self.head = new_node
    self.size += 1

  def pop(self):
    if self.isEmpty():
      return "Stack is empty"
    popped_node = self.head
    self.head = self.head.next
    self.size -= 1
    return popped_node.value

  def peek(self):
    if self.isEmpty():
      return "Stack is empty"
    return self.head.value

  def isEmpty(self):
    return self.size == 0

  def stackSize(self):
    return self.size

  def traverseAndPrint(self):
    currentNode = self.head
    while currentNode:
      print(currentNode.value, end=" -> ")
      currentNode = currentNode.next
    print()

myStack = Stack()
myStack.push('A')
myStack.push('B')
myStack.push('C')

print("LinkedList: ", end="")
myStack.traverseAndPrint()
print("Peek: ", myStack.peek())
print("Pop: ", myStack.pop())
print("LinkedList after Pop: ", end="")
myStack.traverseAndPrint()
print("isEmpty: ", myStack.isEmpty())
print("Size: ", myStack.stackSize())

print("----------------------------")

# =====================================================
# PILAS — Evaluación de expresión en notación PREFIJA
# Ejemplo: * + 2 3 4  →  (2 + 3) * 4  =  20
#
# ¿Por qué una pila?
# Porque necesitamos "recordar" los números mientras
# encontramos el operador. El último número que entramos
# es el primero que necesitamos → LIFO.
# =====================================================

expresion = ['*', '+', '2', '3', '4']  # leemos de derecha a izquierda

pila = []

# Recorremos la expresión al revés
for token in reversed(expresion):
    if token.lstrip('-').isdigit():          # si es número, lo apilamos
        pila.append(int(token))
        print(f"  Push {token}  → pila: {pila}")
    else:                                    # si es operador, sacamos dos números
        a = pila.pop()
        b = pila.pop()
        print(f"  Pop {a} y {b} para '{token}'")

        if token == '+':
            resultado = a + b
        elif token == '-':
            resultado = a - b
        elif token == '*':
            resultado = a * b
        elif token == '/':
            resultado = a / b

        pila.append(resultado)              # el resultado vuelve a la pila
        print(f"  Resultado parcial {resultado} → pila: {pila}")

print("\nResultado final:", pila[0])        # queda un solo valor: la respuesta
# Salida esperada: 20