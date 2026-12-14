class min_heap:
	def __init__(self):
		self._items: list = []

	def _sift_up(self, index: int) -> None:
		parent = (index - 1) // 2
		while parent >= 0 and self._items[parent] > self._items[index]:
			self._swap(index, parent)
			index = parent
			parent = (index - 1) // 2

	def _sift_down(self, index: int) -> None:
		left_child_index = 2 * index + 1
		right_child_index = 2 * index + 2
		smallest_index = index

		items_length = len(self._items)

		while True:
			if left_child_index < items_length and self._items[left_child_index] < self._items[smallest_index]:
				smallest_index = left_child_index
			if right_child_index < items_length and self._items[right_child_index] < self._items[smallest_index]:
				smallest_index = right_child_index

			if smallest_index == index:
				return
			
			self._swap(index, smallest_index)
			index = smallest_index
			left_child_index = 2 * index + 1
			right_child_index = 2 * index + 2


	def _swap(self, index_a: int, index_b) -> None:
		self._items[index_a], self._items[index_b] = self._items[index_b], self._items[index_a]

	def __len__(self) -> int:
		return len(self._items)

	def insert(self, item) -> None:
		self._items.append(item)
		self._sift_up(len(self._items) - 1)

	def extract_min(self):
		self._swap(0, len(self._items) - 1)
		temp = self._items.pop()

		self._sift_down(0)

		return temp

	def min(self):
		return self._items[0]

	def empty(self) -> bool:
		return not self._items