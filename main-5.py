import uuid
from queue import Queue, LifoQueue

import networkx as nx
import matplotlib.pyplot as plt


class Node:
  def __init__(self, key, color="skyblue"):
    self.left = None
    self.right = None
    self.val = key
    self.color = color
    self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
  if node is not None:
    graph.add_node(node.id, color=node.color, label=node.val)
    if node.left:
      graph.add_edge(node.id, node.left.id)
      l = x - 1 / 2 ** layer
      pos[node.left.id] = (l, y - 1)
      l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
    if node.right:
      graph.add_edge(node.id, node.right.id)
      r = x + 1 / 2 ** layer
      pos[node.right.id] = (r, y - 1)
      r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
  return graph


def draw_tree(tree_root):
  tree = nx.DiGraph()
  pos = {tree_root.id: (0, 0)}
  tree = add_edges(tree, tree_root, pos)

  colors = [node[1]['color'] for node in tree.nodes(data=True)]
  labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

  plt.figure(figsize=(8, 5))
  nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
  plt.show()


def generate_color(step, total_steps):
  intensity = int(255 * (step / total_steps))
  return f'#{intensity:02x}{intensity // 2:02x}{255 - intensity // 2:02x}'


def dfs_traversal(root):
  if not root:
    return []
  
  stack = LifoQueue()
  stack.put(root)
  visited = []
  
  while not stack.empty():
    node = stack.get()
    visited.append(node)
    
    if node.right:
      stack.put(node.right)
    if node.left:
      stack.put(node.left)
  
  total = len(visited)
  for i, node in enumerate(visited):
    node.color = generate_color(i, total - 1)
  
  return visited


def bfs_traversal(root):
  if not root:
    return []
  
  queue = Queue()
  queue.put(root)
  visited = []
  
  while not queue.empty():
    node = queue.get()
    visited.append(node)
    
    if node.left:
      queue.put(node.left)
    if node.right:
      queue.put(node.right)
  
  total = len(visited)
  for i, node in enumerate(visited):
    node.color = generate_color(i, total - 1)
  
  return visited


if __name__ == "__main__":
  root = Node(0)
  root.left = Node(4)
  root.left.left = Node(5)
  root.left.right = Node(10)
  root.right = Node(1)
  root.right.left = Node(3)

  print("Обхід у глибину (DFS):")
  dfs_traversal(root)
  draw_tree(root)

  root2 = Node(0)
  root2.left = Node(4)
  root2.left.left = Node(5)
  root2.left.right = Node(10)
  root2.right = Node(1)
  root2.right.left = Node(3)

  print("\nОбхід у ширину (BFS):")
  bfs_traversal(root2)
  draw_tree(root2)

