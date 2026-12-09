from tree_node import tree_node, Week, Day
from interval import interval


class tree:
	id_counter = 0

	def __init__(self, name: str):
		self._root: tree_node = None
		self.name = name

	def insert(self, name: str, week: Week, day: Day, interval: interval) -> None:
		self.root = self._insert(self.root, name, week, day, interval)

	def _insert(self, root: tree_node, name: str, week: Week, day: Day, interval: interval) -> tree_node:
		if root is None:
			tree.id_counter += 1
			return tree_node(tree.id_counter, name, week, day, interval)

		compare_result = root.compare(week, day, interval)
		if compare_result == tree_node.compare_result.GREATER:
			root.left = self._insert(root.left, name, week, day, interval)
		elif compare_result == tree_node.compare_result.LESS:
			root.right = self._insert(root.right, name, week, day, interval)
		else:
			raise ValueError(f"conflict: \"{root.name}\".")

		return root

	def find_by_id(self, id: int) -> tree_node:
		return self._find_by_id(self.root, id)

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
		self.root = self._delete(self.root, week, day, interval)

	def _delete(self, root: tree_node, week: Week, day: Day, interval: interval) -> tree_node:
		if root is None:
			raise LookupError("reservation not found.")

		compare_result = root.compare(week, day, interval)
		if compare_result == tree_node.compare_result.GREATER:
			root.left = self._delete(root.left, week, day, interval)
		elif compare_result == tree_node.compare_result.LESS:
			root.right = self._delete(root.right, week, day, interval)
		elif root.left == root.right:
			return None
		elif root.left is None:
			return root.right
		elif root.right is None:
			return root.left
		else:
			parent = root.right
			while parent.left.left is not None:
				parent = parent.left

			root = parent.left
			if parent.left.right is not None:
				parent.left = parent.left.right
			else:
				parent.left = None

		return root