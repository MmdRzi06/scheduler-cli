from tree import tree
from tree_node import tree_node, Week, Day
from interval import interval
from min_heap import min_heap
import argparse

class container:
	def __init__(self):
		self._trees: dict[str, tree] = {}

	def _check_room(self, room_name: str) -> None:
		if room_name not in self._trees:
			raise KeyError(f"room \"{room_name}\" not found.")

	def add_room(self, room_name: str) -> None:
		if room_name in self._trees:
			raise KeyError(f"room \"{room_name}\" already exists.")

		self._trees[room_name] = tree(room_name)

	def remove_room(self, room_name: str) -> None:
		self._check_room(room_name)

		del self._trees[room_name]

	def find_room(self, room_name: str) -> None:
		if room_name in self._trees:
			print(f"room \"{room_name}\" found.")
		else:
			print(f"room \"{room_name}\" not found.")

	def print_rooms(self) -> None:
		for room_name in self._trees:
			print(room_name)

	def add_reservation(self, room_name: str, name: str, week: Week, day: Day, window: interval) -> None:
		self._check_room(room_name)

		self._trees[room_name].insert(name, week, day, window)

	def remove_reservation(self, room_name: str, week: Week, day: Day, window: interval) -> None:
		self._check_room(room_name)

		self._trees[room_name].delete(week, day, window)

	def add_reservation_weekly(self, room_name: str, name: str, day: Day, window: interval) -> None:
		self._check_room(room_name)

		for week in Week:
			self._trees[room_name].insert(name, week, day, window)

	def remove_reservation_by_id(self, reservation_id: int) -> None:
		for room_name, room in self._trees.items():
			found, node_str = room.delete_by_id(reservation_id)
			if found:
				print(f"reservation removed successfully(room {room_name}):\n\t{node_str}")
				return

		raise LookupError(f"reservation with ID {id} not found.")

	# room_name == None -> print all reservations.
	# room_name != None -> print only the reservations of the specified room.
	def print_reservations(self, room_name: str | None = None) -> None:
		if room_name is not None:
			self._check_room(room_name)
			for node in self._trees[room_name].get_nodes():
				print(str(node))
		else:
			for room in self._trees.values():
				print(f"{room.name}:")
				nodes = room.get_nodes()
				if nodes:
					for node in nodes:
						print(f"\t{str(node)}")
				else:
					print("\tno reservations.")

	def print_peak_occupancy(self) -> None:
		nodes = []

		for room in self._trees.values():
			nodes += room.get_nodes()

		nodes.sort(key=lambda node: (node.week.value, node.day.value, node.window.start))

		heap = min_heap()
		max_num_rooms = 0
		best_node = None

		for node in nodes:
			week = node.week.value
			day = node.day.value

			while not heap.empty() and heap.min() <= (week, day, node.window.start):
				heap.extract_min()

			heap.insert((week, day, node.window.start))

			if len(heap) >= max_num_rooms:
				max_num_rooms = len(heap)
				best_node = node

		if best_node is None:
			print("no reservations.")
		else:
			print(f"{max_num_rooms} rooms, week {node.week.value} {node.day.name.lower()} at {node.window.start.strftime("%H:%M")}")			

	def print_conflicting_reservations(self, room_name: str, week: Week, day: Day, window: interval) -> None:
		self._check_room(room_name)

		conflicting_nodes = self._trees[room_name].get_conflicting_nodes(week, day, window)

		if not conflicting_nodes:
			print("no conflicting reservations found.")
		else:
			print("conflicts:")
			for conflicting_node in conflicting_nodes:
				print(f"\t{str(conflicting_node)}")

	def print_earliest_free_window(self, room_name: str, week: Week, day: Day, window: interval, duration_min: int) -> None:
		self._check_room(room_name)

		window = self._trees[room_name].get_earliest_free_window(week, day, window, duration_min)

		if window is not None:
			print(f"[{str(window)}]")
		else:
			print("no time window found.")