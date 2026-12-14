from tree_node import tree_node, Week, Day
from interval import interval


class tree:
	id_counter: int = 0

	def __init__(self, name: str):
		self._root: tree_node | None = None
		self.name: str = name

	def insert(self, name: str, week: Week, day: Day, interval: interval) -> None:

		def _insert(root: tree_node | None, name: str, week: Week, day: Day, interval: interval) -> tree_node:
			if root is None:
				tree.id_counter += 1
				return tree_node(tree.id_counter, name, week, day, interval)

			comparison_result = root.compare(week, day, interval)
			if comparison_result == tree_node.comparison_result.BEFORE:
				root.left = self._insert(root.left, name, week, day, interval)
			elif comparison_result == tree_node.comparison_result.AFTER:
				root.right = self._insert(root.right, name, week, day, interval)
			else:
				raise ValueError(f"conflict: \"{root.name}\" at [{str(root.interval)}].")

			return tree_node.rebalance(root)

		self._root = _insert(self._root, name, week, day, interval)

	def find_by_id(self, id: int) -> tree_node:

		def _find_by_id(root: tree_node | None, id: int) -> tree_node:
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

		return _find_by_id(self._root, id)

	def delete_by_id(self, id: int) -> tuple[bool, str]:
		node = self.find_by_id(id)
		if node is None:
			return False, None

		node_str = str(node)

		self.delete(node.week, node.day, node.interval)
		return True, node_str

	def delete(self, week: Week, day: Day, interval: interval) -> None:
		
		def _delete(root: tree_node | None, week: Week, day: Day, interval: interval) -> tree_node:
			if root is None:
				raise LookupError("reservation not found.")

			comparison_result = root.compare(week, day, interval)
			if comparison_result == tree_node.comparison_result.OVERLAP:
				raise LookupError("reservation not found.")
			elif comparison_result == tree_node.comparison_result.BEFORE:
				root.left = self._delete(root.left, week, day, interval)
			elif comparison_result == tree_node.comparison_result.AFTER:
				root.right = self._delete(root.right, week, day, interval)
			elif comparison_result == tree_node.comparison_result.SAME:
				if root.left in None and root.right is None:
					return None
				elif root.left is None:
					return root.right
				elif root.right is None:
					return root.left
				else:
					root.right, successor = _get_remove_min_node(root.right)
					successor.left = root.left
					successor.right = root.right
					root = successor

			return tree_node.rebalance(root)

		def _get_remove_min_node(root: tree_node) -> tuple[tree_node, tree_node]:
			if root.left is None:
				return root.right, root
			root.left, smallest = tree._get_remove_min_node(root.left)
			return tree_node.rebalance(root), smallest

		self._root = _delete(self._root, week, day, interval)

	def get_reservations(self) -> list[str]:
		reservation_list = []

		def fill_list(root: tree_node | None) -> None:
			if root is not None:
				fill_list(root.left)
				reservation_list.append(str(root))
				fill_list(root.right)

		fill_list(self._root)
		return reservation_list

	def get_nodes(self) -> list[tree_node]:
		nodes = []

		def fill_list(root: tree_node | None) -> None:
			if root is not None:
				fill_list(root.left)
				nodes.append(root)
				fill_list(root.right)

		fill_list(self.root)
		return nodes

	def get_conflicting_reservations(self, week: Week, day: Day, interval: interval) -> list[str]:
		conflicts = []

		def fill_list(root: tree_node | None) -> None:
			if root is None:
				return
			comparison_result = root.compare(week, day, interval)
			if comparison_result == tree_node.comparison_result.SAME:
				conflicts.append(str(root))
				return
			elif comparison_result == tree_node.comparison_result.OVERLAP:
				conflicts.append(str(root))
				if root.interval.start > interval.start:
					fill_list(root.left)
				if root.interval.end < interval.end:
					fill_list(root.right)
			elif comparison_result == tree_node.comparison_result.AFTER:
				fill_list(root.right)
			else:
				fill_list(root.left)

		fill_list(self._root)
		return conflicts
	