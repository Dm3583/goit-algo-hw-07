from avl import insert

def tree_total_sum(tree):
  if tree:
    return tree.key + tree_total_sum(tree.left) + tree_total_sum(tree.right)
  return 0

if __name__ == "__main__":
  root = None
  test_keys = [1, 4, 8, 23, 5, 6, 34, 3, 5, -3, 5, 2, 1.1, 8]

  for key in test_keys:
    root = insert(root, key)

  print(tree_total_sum(root))
