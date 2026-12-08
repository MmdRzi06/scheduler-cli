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
	def __init__(self, id: int, name: str, week: Week, day: Day, time: interval) -> None:
		self.left = None
		self.right = None

		self.id = id
		self.name = name

		self.week = week
		self.day = day
		self.interval = interval

	# 1 = greater
	# 0 = equal
	# -1 = less
	def compare(self, week: Week, day: Day, interval: interval):
		if self.week.value > week.value:
			return 1
		elif self.week.value < week.value:
			return -1
		elif self.day.value > day.value:
			return 1
		elif self.day.value < day.value:
			return -1
		elif self.interval > interval:
			return 1
		else:
			return 0