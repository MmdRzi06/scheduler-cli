from tree_node import tree_node, Week, Day
from interval import interval
from datetime import time


class tree:
	id_counter: int = 0

	def __init__(self, name: str):
		self._root: tree_node | None = None
		self.name: str = name

	def insert(self, name: str, week: Week, day: Day, window: interval) -> None:

		def _insert(root: tree_node | None, name: str, week: Week, day: Day, window: interval) -> tree_node:
			if root is None:
				tree.id_counter += 1
				return tree_node(tree.id_counter, name, week, day, window)

			comparison_result = root.compare(week, day, window)
			if comparison_result == tree_node.comparison_result.BEFORE:
				root.left = self._insert(root.left, name, week, day, window)
			elif comparison_result == tree_node.comparison_result.AFTER:
				root.right = self._insert(root.right, name, week, day, window)
			else:
				raise ValueError(f"conflict: \"{root.name}\" at [{str(root.window)}].")

			return tree_node.rebalance(root)

		self._root = _insert(self._root, name, week, day, window)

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

		self.delete(node.week, node.day, node.window)
		return True, node_str

	# returns all nodes with the specified name
	def find_by_name(self, name: str) -> list[tree_node]:
		nodes = []

		def fill_list(root: tree_node | None) -> None:
			if root is not None:
				fill_list(root.left)
				if root.name == name:
					nodes.append(root)
				fill_list(root.right)

		fill_list(self._root)
		return nodes
	# deletes all nodes with the specified name and returns their string representations
	def delete_by_name(self, name: str) -> list[str]:
		nodes = self.find_by_name(name)
		node_strs = []

		for node in nodes:
			node_strs.append(str(node))
			self.delete(node.week, node.day, node.window)

		return node_strs

	def delete(self, week: Week, day: Day, window: interval) -> None:
		
		def _delete(root: tree_node | None, week: Week, day: Day, window: interval) -> tree_node:
			if root is None:
				raise LookupError("reservation not found.")

			comparison_result = root.compare(week, day, window)
			if comparison_result == tree_node.comparison_result.OVERLAP:
				raise LookupError("reservation not found.")
			elif comparison_result == tree_node.comparison_result.BEFORE:
				root.left = self._delete(root.left, week, day, window)
			elif comparison_result == tree_node.comparison_result.AFTER:
				root.right = self._delete(root.right, week, day, window)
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

		self._root = _delete(self._root, week, day, window)

		def _get_remove_min_node(root: tree_node) -> tuple[tree_node, tree_node]:
			if root.left is None:
				return root.right, root
			root.left, smallest = tree._get_remove_min_node(root.left)
			return tree_node.rebalance(root), smallest

		self._root = _delete(self._root, week, day, window)

	def get_nodes(self) -> list[tree_node]:
		nodes = []

		def fill_list(root: tree_node | None) -> None:
			if root is not None:
				fill_list(root.left)
				nodes.append(root)
				fill_list(root.right)

		fill_list(self.root)
		return nodes

	def get_conflicting_nodes(self, week: Week, day: Day, window: interval) -> list[tree_node]:
		conflicts = []

		def fill_list(root: tree_node | None) -> None:
			if root is None:
				return
			comparison_result = root.compare(week, day, window)
			if comparison_result == tree_node.comparison_result.SAME:
				conflicts.append(root)
				return
			elif comparison_result == tree_node.comparison_result.OVERLAP:
				conflicts.append(root)
				if root.window.start > window.start:
					fill_list(root.left)
				if root.window.end < window.end:
					fill_list(root.right)
			elif comparison_result == tree_node.comparison_result.AFTER:
				fill_list(root.right)
			else:
				fill_list(root.left)

		fill_list(self._root)
		return conflicts

	def get_earliest_free_window(self, week: Week, day: Day, window: interval, duration_min: int) -> interval | None:
		def minutes_between(start: time, end: time) -> int:
				return (end.hour * 60 + end.minute) - (start.hour * 60 + start.minute)
		
		def add_minutes(t: time, minutes: int) -> time:
			total = t.hour * 60 + t.minute + minutes
			result_hr = total // 60
			result_min =  total % 60
			return time(result_hr, result_min)

		if minutes_between(window.start, window.end) < duration_min:
			raise ValueError("the window is too short.")
		
		conflicting_nodes = self.get_conflicting_nodes(week, day, window)
		if not conflicting_nodes:
			end_time = add_minutes(window.start, duration_min)
			return interval(window.start.hour, window.start.minute, end_time.hour, end_time.minute)

		start = window.start
		end = conflicting_nodes[0].window.start

		for i in range(len(conflicting_nodes)):
			if minutes_between(start, end) >= duration_min:
				end_time = add_minutes(start, duration_min)
				return interval(start.hour, start.minute , end_time.hour, end_time.minute)
			
			start = conflicting_nodes[i].window.end

			if i != len(conflicting_nodes) - 1:
				end = conflicting_nodes[i + 1].window.start
			else:
				end = window.end

		if minutes_between(start, window.end) >= duration_min:
			end_time = add_minutes(start, duration_min)
			return interval(start.hour, start.minute, end_time.hour, end_time.minute)

		return None