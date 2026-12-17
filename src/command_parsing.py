import argparse
from tree_node import Week, Day
from interval import interval
from datetime import datetime
import container

def _parse_week(value: str) -> Week:
	try:
		return Week(int(value))
	except ValueError:
		raise argparse.ArgumentTypeError(f"invalid week number \"{value}\". expected [1-9].")

def _parse_day(value: str) -> Day:
	match value:
		case "sat": return Day.SATURDAY
		case "sun": return Day.SUNDAY
		case "mon": return Day.MONDAY
		case "tue": return Day.TUESDAY
		case "wed": return Day.WEDNESDAY
		case "thu": return Day.THURSDAY
		case "fri": return Day.FRIDAY
		case _: raise argparse.ArgumentTypeError(f"invalid week day \"{value}\", expected [sat, sun...fri].")

def _parse_interval(value: str) -> interval:
	try:
		start, end = value.split("-")

		start = datetime.strptime(start, "%H:%M").time()
		end = datetime.strptime(end, "%H:%M").time()

		return interval(start.hour, start.minute, end.hour, end.minute)
	except ValueError:
		raise argparse.ArgumentTypeError(f"invalid time window \"{value}\". expected hh:mm-hh:mm.")
	
def _parse_id(value: str) -> int:	
	try:
		id = int(value)
		if id < 1:
			raise ValueError
		
		return id
	except ValueError:
		raise argparse.ArgumentTypeError(f"invalid id \"{value}\". expected [1, 2, ...].")
	
def _parse_duration(value: str) -> int:
	try:
		duration = int(value)
		if duration < 1:
			raise ValueError
		
		return duration
	except ValueError:
		raise argparse.ArgumentTypeError(f"invalid duration \"{value}\". expected [1, 2, ...].")
	

def _add_room(args) -> None:
	container.add_room(args.room_name)

def _remove_room(args) -> None:
	container.remove_room(args.room_name)

def _find_room(args) -> None:
	container.find_room(args.room_name)

def _list_rooms(args) -> None:
	container.print_rooms()

def _add_reservation(args) -> None:
	container.add_reservation(args.room_name, args.reservation_name, args.week, args.day, args.time_window)

def _remove_reservation(args) -> None:
	container.remove_reservation(args.room_name, args.week, args.day, args.time_window)

def _add_reservation_weekly(args) -> None:
	container.add_reservation_weekly(args.room_name, args.reservation_name, args.day, args.time_window)

def _find_reservation_by_id(args) -> None:
	container.find_reservation_by_id(args.id)

def _remove_reservation_by_id(args) -> None:
	container.remove_reservation_by_id(args.id)

def _find_reservations_by_name(args) -> None:
	container.find_reservations_by_name(args.reservation_name, args.room)

def _remove_reservations_by_name(args) -> None:
	container.remove_reservations_by_name(args.reservation_name, args.room)

def _list_reservations(args) -> None:
	container.print_reservations(args.room)

def _print_peak(args) -> None:
	container.print_peak_occupancy()

def _check(args) -> None:
	container.print_conflicting_reservations(args.room_name, args.week, args.day, args.time_window)

def _free(args) -> None:
	container.print_earliest_free_window(args.room_name, args.week, args.day, args.time_window, args.duration)

_parser = argparse.ArgumentParser(
	prog="scheduler",
    description="a command-line application for managing room reservations."
)

def run() -> None:
	args = _parser.parse_args()
	args.func(args)

_subparsers = _parser.add_subparsers(
	title="commands",
    prog="scheduler",
    dest="command",
    required=True
)

_add_room_parser = _subparsers.add_parser(
	name="add-room",
	description="add a room.",
	help="add a room."
)
_add_room_parser.add_argument("room_name", type=str)
_add_room_parser.set_defaults(func=_add_room)

_remove_room_parser = _subparsers.add_parser(
	name="remove-room",
	description="remove a room.",
	help="remove a room"
)
_remove_room_parser.add_argument("room_name", type=str)
_remove_room_parser.set_defaults(func=_remove_room)

_find_room_parser = _subparsers.add_parser(
	name="find-room",
	description="find a room.",
	help="find a room."
)
_find_room_parser.add_argument("room_name", type=str)
_find_room_parser.set_defaults(func=_find_room)

_list_rooms_parser = _subparsers.add_parser(
	name="list-rooms",
	description="list all rooms.",
	help="list all rooms."
)
_list_rooms_parser.set_defaults(func=_list_rooms)

_add_reservation_parser = _subparsers.add_parser(
	name="add",
	description="add a reservation to a room.",
	help="add a reservation to a room."
)
_add_reservation_parser.add_argument("room_name", type=str)
_add_reservation_parser.add_argument("reservation_name", type=str)
_add_reservation_parser.add_argument("week", type=_parse_week)
_add_reservation_parser.add_argument("day", type=_parse_day)
_add_reservation_parser.add_argument("time_window", type=_parse_interval)
_add_reservation_parser.set_defaults(func=_add_reservation)

_remove_reservation_parser = _subparsers.add_parser(
	name="remove",
	description="remove a resrvation from a room.",
	help="remove a reservation from a room."
)
_remove_reservation_parser.add_argument("room_name", type=str)
_remove_reservation_parser.add_argument("week", type=_parse_week)
_remove_reservation_parser.add_argument("day", type=_parse_day)
_remove_reservation_parser.add_argument("time_window", type=_parse_interval)
_remove_reservation_parser.set_defaults(func=_remove_reservation)

_add_reservation_weekly_parser = _subparsers.add_parser(
	name="add-weekly",
	description="add a reservation on every week..",
	help="add a reservation on every week."
)
_add_reservation_weekly_parser.add_argument("room_name", type=str)
_add_reservation_weekly_parser.add_argument("reservation_name", type=str)
_add_reservation_weekly_parser.add_argument("day", type=_parse_day)
_add_reservation_weekly_parser.add_argument("time_window", type=_parse_interval)
_add_reservation_weekly_parser.set_defaults(func=_add_reservation_weekly)

_find_reservation_by_id_parser = _subparsers.add_parser(
	name="find-id",
	description="find a reservation by id.",
	help="find a reservation by id."
)
_find_reservation_by_id_parser.add_argument("id", type=_parse_id)
_find_reservation_by_id_parser.set_defaults(func=_find_reservation_by_id)

_remove_reservation_by_id_parser = _subparsers.add_parser(
	name="remove-id",
	description="remove a reservation by id.",
	help="remove a reservation by id."
)
_remove_reservation_by_id_parser.add_argument("id", type=_parse_id)
_remove_reservation_by_id_parser.set_defaults(func=_remove_reservation_by_id)

_find_reservations_by_name_parser = _subparsers.add_parser(
	name="find-name",
	description="find all reservations with the specified name.",
	help="find all reservations with the specified name."
)
_find_reservations_by_name_parser.add_argument("reservation_name", type=str)
_find_reservations_by_name_parser.add_argument("--room", type=str)
_find_reservations_by_name_parser.set_defaults(func=_find_reservations_by_name)

_remove_reservations_by_name_parser = _subparsers.add_parser(
	name="remove-name",
	description="remove all reservations with the specified name.",
	help="remove all reservations with the specified name."
)
_remove_reservations_by_name_parser.add_argument("reservation_name", type=str)
_remove_reservations_by_name_parser.add_argument("--room", type=str)
_remove_reservations_by_name_parser.set_defaults(func=_remove_reservations_by_name)

_list_reservations_parser = _subparsers.add_parser(
	name="list",
	description="list all reservations.",
	help="list all reservations."
)
_list_reservations_parser.add_argument("--room", type=str)
_list_reservations_parser.set_defaults(func=_list_reservations)

_peak_parser = _subparsers.add_parser(
	name="peak",
	description="print peak occupancy time.",
	help="print peak occupancy time."
)
_peak_parser.set_defaults(func=_print_peak)

_check_parser = _subparsers.add_parser(
	name="check",
	description="list all conflicting reservations.",
	help="list all conflicting reservations."
)
_check_parser.add_argument("room_name", type=str)
_check_parser.add_argument("week", type=_parse_week)
_check_parser.add_argument("day", type=_parse_day)
_check_parser.add_argument("time_window", type=_parse_interval)
_check_parser.set_defaults(func=_check)

_free_parser = _subparsers.add_parser(
	name="free",
	description="print earliest free window with the specified duration.",
	help="print earliest free window with the specified duration."
)
_free_parser.add_argument("room_name", type=str)
_free_parser.add_argument("week", type=_parse_week)
_free_parser.add_argument("day", type=_parse_day)
_free_parser.add_argument("time_window", type=_parse_interval)
_free_parser.add_argument("duration", type=_parse_duration)
_free_parser.set_defaults(func=_free)