from tree import tree
from tree_node import tree_node, Week, Day
from interval import interval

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

	def find_room(self, room_name: str) -> bool:
		if room_name in self._trees:
			print(f"room \"{room_name}\" found.")
		else:
			print(f"room \"{room_name}\" not found.")

	def list_rooms(self) -> list[str]:
		for room in self._trees:
			print(room)

	def add_reservation(self, room_name: str, name: str, week: Week, day: Day, interval: interval) -> None:
		self._check_room(room_name)

		self._trees[room_name].insert(name, week, day, interval)

	def remove_reservation(self, room_name: str, week: Week, day: Day, interval: interval) -> None:
		self._check_room(room_name)

		self._trees[room_name].delete(week, day, interval)

	def add_reservation_weekly(self, room_name: str, name: str, day: Day, interval: interval) -> None:
		self._check_room(room_name)

		for week in Week:
			self._trees[room_name].insert(name, week, day, interval)

	def remove_reservation_by_id(self, reservation_id: int) -> None:
		for room_name, room in self._trees.items():
			found, node_str = room.delete_by_id(reservation_id)
			if found:
				print(f"reservation removed successfully(room {room_name}):\n\t{node_str}")
				return

		raise LookupError(f"reservation with ID {id} not found.")

	# room_name == None -> print all reservations.
	# room_name != None -> print only the reservations of the specified room.
	def list_reservations(self, room_name: str | None = None) -> None:
		if room_name is not None:
			for reservation_str in self._trees[room_name].get_reservations():
				print(reservation_str)
		else:
			for room in self._trees.values():
				print(f"{room.name}:")
				reservation_list = room.get_reservations()
				if reservation_list:
					for reservation_str in reservation_list:
						print(f"\t{reservation_str}")
				else:
					print("\tno reservations")