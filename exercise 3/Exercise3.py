# 1. MoMo: Push ["Dial", "PIN", "Confirm"]. Undo one. Which is left?
# Stack operations (LIFO)
momo_stack = []
momo_stack.append("Dial")
momo_stack.append("PIN")
momo_stack.append("Confirm")
momo_stack.pop()  # Undo one (removes "Confirm")
print("MoMo left on stack:", momo_stack)  # ['Dial', 'PIN']

# 2. UR pushes ["Lab1", "Lab2", "Lab3"]. Pop all. Which remains?
ur_stack = []
ur_stack.append("Lab1")
ur_stack.append("Lab2")
ur_stack.append("Lab3")
ur_stack.pop()
ur_stack.pop()
ur_stack.pop()
print("UR stack after popping all:", ur_stack)  # []

# 3. Reverse "QUEUEFIFO" using stack
word = "QUEUEFIFO"
stack = []
for ch in word:
    stack.append(ch)
reversed_word = ""
while stack:
    reversed_word += stack.pop()
print("Reversed 'QUEUEFIFO':", reversed_word)  # 'OFIFEUEUQ'

# 4. RRA: 9 citizens queue. After 6 served, who is front?
from collections import deque
rra_queue = deque(['Citizen'+str(i) for i in range(1, 10)])
for _ in range(6):  # serve 6
    rra_queue.popleft()
print("Front citizen at RRA:", rra_queue[0])  # Citizen7

# 5. Nyabugogo: 8 buses queue. Who departs first?
buses_queue = deque(['Bus'+str(i) for i in range(1, 9)])
departed_first = buses_queue.popleft()
print("First bus to depart Nyabugogo:", departed_first)  # Bus1

# 6. Queue vs Stack for canteen food ordering
def canteen_order_example():
    print("\nCanteen Food Ordering:")
    print("Queue: Orders are served in the order they arrive (FIFO).")
    print("Stack: Would serve the last order first (LIFO), which is not practical for food service.")

canteen_order_example()