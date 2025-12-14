from avl import insert, max_value_node

def get_tree_max_value(tree):
  max_node = max_value_node(tree)
  return max_node.key if max_node else None

if __name__ == "__main__":
  root = None
  test_keys = [10, 20, 30, 58, -5, 25, 28, 20, 27, -1, 10]

  for key in test_keys:
    root = insert(root, key)

  print(get_tree_max_value(root))
