type MyTree = (Leaf u24) | (Node ~left ~right u24)

def test_match(tree):
  match tree {
    MyTree/Leaf(value): value
    MyTree/Node(left, right, value): value
  }

def main():
  return test_match(MyTree/Leaf(42))
