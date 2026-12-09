from tree_node import tree_node, Week, Day
from interval import interval


class tree:
	id_counter: int = 0

	def __init__(self, name: str):
		self._root: tree_node = None
		self.name = name

	def insert(self, name: str, week: Week, day: Day, interval: interval) -> None:
		self._root = self._insert(self._root, name, week, day, interval)

	def _insert(self, root: tree_node, name: str, week: Week, day: Day, interval: interval) -> tree_node:
		if root is None:
			tree.id_counter += 1
			return tree_node(tree.id_counter, name, week, day, interval)

		comparison_result = root.compare(week, day, interval)
		if comparison_result == tree_node.comparison_result.AFTER:
			root.left = self._insert(root.left, name, week, day, interval)
		elif comparison_result == tree_node.comparison_result.BEFORE:
			root.right = self._insert(root.right, name, week, day, interval)
		else:
			raise ValueError(f"conflict: \"{root.name}\" at [{str(root.interval)}].")

		return tree_node.rebalance(root)

	def find_by_id(self, id: int) -> tree_node:
		return self._find_by_id(self._root, id)

	def _find_by_id(self, root: tree_node, id: int) -> tree_node:
		if root is None:
			return None

		if root.id == id:
			return root

		left_subtree_result = self._find_by_id(root.left, id)
		if left_subtree_result is not None:
			return left_subtree_result
		
		right_subtree_result = self._find_by_id(root.right, id)
		if right_subtree_result is not None:
			return right_subtree_result

		return None

	def delete(self, week: Week, day: Day, interval: interval) -> None:
		self._root = self._delete(self._root, week, day, interval)

	def _delete(self, root: tree_node, week: Week, day: Day, interval: interval) -> tree_node:
		if root is None:
			raise LookupError("reservation not found.")

		comparison_result = root.compare(week, day, interval)
		if comparison_result == tree_node.comparison_result.OVERLAP:
			raise LookupError("reservation not found.")
		elif comparison_result == tree_node.comparison_result.AFTER:
			root.left = self._delete(root.left, week, day, interval)
		elif comparison_result == tree_node.comparison_result.BEFORE:
			root.right = self._delete(root.right, week, day, interval)
		elif comparison_result == tree_node.comparison_result.SAME:
			if root.left in None and root.right is None:
				return None
			elif root.left is None:
				return root.right
			elif root.right is None:
				return root.left
			else:
				root.right, successor = tree._get_remove_min_node(root.right)
				successor.left = root.left
				successor.right = root.right
				root = successor

		return tree_node.rebalance(root)

	# returns new root, smallest node
	@staticmethod
	def _get_remove_min_node(root: tree_node):
		if root.left is None:
			return root.right, root
		root.left, smallest = tree._get_remove_min_node(root.left)
		return tree_node.rebalance(root), smallest