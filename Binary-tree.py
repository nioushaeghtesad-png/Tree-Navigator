class Node:
    def __init__(self, value=None, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def create_dict(root):
    queue = [root]
    result = {}
    while queue:
        curr = queue.pop(0)
        if curr:
            result[curr.value] = (curr.left.value if curr.left else None, curr.right.value if curr.right else None)
            queue.append(curr.left)
            queue.append(curr.right)
    return result

def bfs(root):
    queue = [root]
    result = []
    while queue:
        curr = queue.pop(0)
        if curr:
            result.append(curr.value)
            queue.append(curr.left)
            queue.append(curr.right)
    return result

def dfs(root):
    if not root:
        return []
    return [root.value] + dfs(root.left) + dfs(root.right)

print("Please enter the value:")
root_val = input()

root = Node(root_val)

while True:
    print("Please enter which node you want to add new child to (or 0 to finish):")
    node_val = input()
    if node_val == '0':
        break

    queue = [root]
    curr = None
    while queue:
        check_curr = queue.pop(0)
        if check_curr.value == node_val:
            curr = check_curr
            break
        if check_curr.left:
            queue.append(check_curr.left)
        if check_curr.right:
            queue.append(check_curr.right)
    if curr is None:
        print("Node not found.")
        continue

    print("Please enter the left child value %s (or 0 if none):" % node_val)
    left_val = input()
    if left_val != '0' and curr.value != left_val:
        curr.left = Node(left_val)
    if curr.value == left_val:
        print("%s cannot be child of %s" % (left_val, curr.value))

    print("Please enter the right child value %s (or 0 if none):" % node_val)
    right_val = input()
    if right_val != '0' and curr.value != right_val:
        curr.right = Node(right_val)

    if curr.value == right_val:
        print("%s cannot be child of %s" % (right_val, curr.value))

node_dict = create_dict(root)
print("Node dictionary:", node_dict)

bfs_order = bfs(root)
print("BFS order:", bfs_order)

dfs_order = dfs(root)
print("DFS order:", dfs_order)
