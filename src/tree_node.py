from interval import interval
from enum import Enum

class Week(Enum):
	ONE = 1
	TWO = 2
	THREE = 3
	FOUR = 4
	FIVE = 5
	SIX = 6
	SEVEN = 7
	EIGHT = 8
	NINE = 9

class Day(Enum):
	SATURDAY = 1
	SUNDAY = 2
	MONDAY = 3
	TUESDAY = 4
	WEDNESDAY = 5
	THURSDAY = 6
	FRIDAY = 7

class tree_node:

	def __init__(self, id: int, name: str, week: Week, day: Day, window: interval) -> None:
		self.left: tree_node | None = None
		self.right: tree_node | None = None

		self.id: int = id
		self.name: str = name

		self.week: Week  = week
		self.day: Day = day
		self.window: interval = window

		self._height: int = 1

	class comparison_result(Enum):
		AFTER = 1
		SAME = 2
		BEFORE = 3
		OVERLAP = 4

	def compare(self, week: Week, day: Day, window: interval) -> tree_node.comparison_result:
		if self.week.value > week.value:
			return self.comparison_result.BEFORE
		elif self.week.value < week.value:
			return self.comparison_result.AFTER
		elif self.day.value > day.value:
			return self.comparison_result.BEFORE
		elif self.day.value < day.value:
			return self.comparison_result.AFTER
		else:
			interval_comp_result = self.window.compare(window)
			if interval_comp_result == interval.comparison_result.AFTER:
				return self.comparison_result.AFTER
			elif interval_comp_result == interval.comparison_result.SAME:
				return self.comparison_result.SAME
			elif interval_comp_result == interval.comparison_result.BEFORE:
				return self.comparison_result.BEFORE
			else:
				return self.comparison_result.OVERLAP

	@staticmethod
	def _get_height(node: tree_node | None) -> int:
		if node is None:
			return 0
		return node._height

	
	def _update_height(self) -> None:
		self._height = 1 + max(tree_node._get_height(self.left), tree_node._get_height(self.right))

	def _balance_factor(self) -> int:
		return tree_node._get_height(self.left) - tree_node._get_height(self.right)
	
	@staticmethod
	def _rotate_node_left(node: tree_node) -> tree_node:
		right_child: tree_node = node.right
		node.right = right_child.left
		right_child.left = node
		node._update_height()
		right_child._update_height()
		return right_child

	@staticmethod
	def _rotate_node_right(node: tree_node) -> tree_node:
		left_child: tree_node = node.left
		node.left = left_child.right
		left_child.right = node
		node._update_height()
		left_child._update_height()
		return left_child

	@staticmethod
	def rebalance(node: tree_node) -> tree_node:
		node._update_height()
		balance_factor = node._balance_factor()

		if balance_factor > 1:
			if node.left._balance_factor() < 0:
				node.left = tree_node._rotate_node_left(node.left)
			return tree_node._rotate_node_right(node)
		elif balance_factor < -1:
			if node.right._balance_factor() > 0:
				node.right = tree_node._rotate_node_right(node.right)
			return tree_node._rotate_node_left(node)

		return node

	def __str__(self) -> str:
		return f"ID {self.id} \"{self.name}\" week {self.week.value} {self.day.name.lower()} [{self.window}]"