'''First task'''
# Pre-order traversal
def pre_order(node):
    '''pre_order function'''
    if not node:
        return []

    res = [node.data]

    left_res = pre_order(node.left)
    res.extend(left_res)

    right_res = pre_order(node.right)
    res.extend(right_res)

    return res

# In-order traversal
def in_order(node):
    '''in_order function'''
    if not node:
        return []

    res = []

    left_res = in_order(node.left)
    res.extend(left_res)

    res.append(node.data)

    right_res = in_order(node.right)
    res.extend(right_res)

    return res

# Post-order traversal
def post_order(node):
    '''post_order function'''
    if not node:
        return []

    res = []

    left_res = post_order(node.left)
    res.extend(left_res)

    right_res = post_order(node.right)
    res.extend(right_res)

    res.append(node.data)

    return res
