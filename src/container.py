from tree import tree
from tree_node import Week, Day
from interval import interval
from min_heap import min_heap
import json_serialization
import file_manager

_trees: dict[str, tree] = {}

def load() -> None:
	global _trees
	_trees = json_serialization.get_trees_from_file(file_manager.TREES_FILE_PATH)
	tree.id_counter = json_serialization.get_id_counter_from_file(file_manager.TREE_ID_COUNTER_FILE_PATH)

def _save() -> None:
	json_serialization.write_trees_to_file(file_manager.TREES_FILE_PATH, _trees)
	json_serialization.write_id_counter_to_file(file_manager.TREE_ID_COUNTER_FILE_PATH, tree.id_counter)



def _check_room(room_name: str) -> None:
	if room_name not in _trees:
		raise LookupError(f"room \"{room_name}\" not found.")

def add_room(room_name: str) -> None:
	if room_name in _trees:
		raise LookupError(f"room \"{room_name}\" already exists.")
	
	_trees[room_name] = tree(room_name)

	_save()

def remove_room(room_name: str) -> None:
	_check_room(room_name)

	del _trees[room_name]

	_save()

def find_room(room_name: str) -> None:
	if room_name in _trees:
		print(f"room \"{room_name}\" found.")
	else:
		print(f"room \"{room_name}\" not found.")

def print_rooms() -> None:
	for room_name in _trees:
		print(room_name)

def add_reservation(room_name: str, name: str, week: Week, day: Day, window: interval) -> None:
	_check_room(room_name)

	_trees[room_name].insert(name, week, day, window)

	_save()

def remove_reservation(room_name: str, week: Week, day: Day, window: interval) -> None:
	_check_room(room_name)

	_trees[room_name].delete(week, day, window)

	_save()

def add_reservation_weekly(room_name: str, name: str, day: Day, window: interval) -> None:
	_check_room(room_name)

	for week in Week:
		_trees[room_name].insert(name, week, day, window)

	_save()

def find_reservation_by_id(reservation_id: int) -> None:
	for room_name, room in _trees.items():
		node = room.find_by_id(reservation_id)
		if node is not None:
			print(f"reservation found (room \"{room_name}):\n   {node}")
			return

	raise LookupError(f"reservation with ID {reservation_id} not found.")

def remove_reservation_by_id(reservation_id: int) -> None:
	for room_name, room in _trees.items():
		node_str = room.delete_by_id(reservation_id)
		if node_str is not None:
			print(f"reservation removed successfully (room \"{room_name}\"):\n   {node_str}")
			_save()
			return

	raise LookupError(f"reservation with ID {reservation_id} not found.")

def find_reservations_by_name(reservation_name: str, room_name: str | None = None) -> None:
	if room_name is not None:
		_check_room(room_name)
		nodes = _trees[room_name].find_by_name(reservation_name)
		if nodes:
			for node in nodes:
				print(node)
		else:
			print(f"no reservations with name \"{reservation_name}\" found in room \"{room_name}\"")
	else:
		for room in _trees.values():
			print(f"room \"{room.name}\":")
			nodes = room.find_by_name(reservation_name)
			if nodes:
				for node in nodes:
					print(f"   {node}")
			else:
				print(f"   no reservations found with the name \"{reservation_name}\".")

def remove_reservations_by_name(reservation_name: str, room_name: str | None = None) -> None:
	if room_name is not None:
		_check_room(room_name)
		node_strs = _trees[room_name].delete_by_name(reservation_name)
		if node_strs:
			print("removed reservations:")
			for node_str in node_strs:
				print(f"   {node_str}")
		else:
			print(f"no reservations with name \"{reservation_name}\" found in room \"{room_name}\"")
	else:
		for room in _trees.values():
			print(f"room \"{room.name}\":")
			node_strs = room.delete_by_name(reservation_name)
			if node_strs: 
				for node_str in node_strs:
					print(f"   {node_str}")
			else:
				print(f"   no reservations found with the name \"{reservation_name}\".")

	_save()

# room_name == None -> print all reservations.
# room_name != None -> print only the reservations of the specified room.
def print_reservations(room_name: str | None = None) -> None:
	if room_name is not None:
		_check_room(room_name)
		for node in _trees[room_name].get_nodes():
			print(node)
	else:
		for room in _trees.values():
			print(f"{room.name}:")
			nodes = room.get_nodes()
			if nodes:
				for node in nodes:
					print(f"   {node}")
			else:
				print("   no reservations.")

def print_peak_occupancy() -> None:
	nodes = []

	for room in _trees.values():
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

def print_conflicting_reservations(room_name: str, week: Week, day: Day, window: interval) -> None:
	_check_room(room_name)

	conflicting_nodes = _trees[room_name].get_conflicting_nodes(week, day, window)

	if not conflicting_nodes:
		print("no conflicting reservations found.")
	else:
		print("conflicts:")
		for conflicting_node in conflicting_nodes:
			print(f"   {conflicting_node}")

def print_earliest_free_window(room_name: str, week: Week, day: Day, window: interval, duration_min: int) -> None:
	_check_room(room_name)

	window = _trees[room_name].get_earliest_free_window(week, day, window, duration_min)

	if window is not None:
		print(f"[{window}]")
	else:
		print("no time window found.")