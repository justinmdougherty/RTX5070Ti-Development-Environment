type MyTree:
  Leaf { value }
  Node { ~left, ~right, value }

def tree_sum(tree):
  match tree:
    case MyTree/Leaf:
      return tree.value
    case MyTree/Node:
      left_sum = tree_sum(tree.left)
      right_sum = tree_sum(tree.right)
      return left_sum + right_sum + tree.value

def main():
  tree = MyTree/Node { 
    left: MyTree/Leaf { value: 1 }, 
    right: MyTree/Leaf { value: 2 }, 
    value: 10 
  }
  return tree_sum(tree)
