'''second task'''
def tree_by_levels(node):
    '''tree_by_levels function'''
    if not node:
        return []

    res = []
    queue = [node]

    while queue:
        curr = queue.pop(0)
        res.append(curr.value)
        if curr.left:
            queue.append(curr.left)
        if curr.right:
            queue.append(curr.right)

    return res
