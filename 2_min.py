from avl import insert, min_value_node

def get_tree_min_value(tree):
  min_node = min_value_node(tree)
  return min_node.key if min_node else None

if __name__ == "__main__":
  root = None
  test_keys = [0.2, 100, 3, 90, -5, 17, 11, -6, 27, -1, 1, 0, 6]

  for key in test_keys:
    root = insert(root, key)

  print(get_tree_min_value(root))