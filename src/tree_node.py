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

	class compare_result(Enum):
		GREATER = 1
		EQUAL = 2
		LESS = 3
		
	def compare(self, week: Week, day: Day, interval: interval) -> compare_result:
		if self.week.value > week.value:
			return self.compare_result.GREATER
		elif self.week.value < week.value:
			return self.compare_result.LESS
		elif self.day.value > day.value:
			return self.compare_result.GREATER
		elif self.day.value < day.value:
			return self.compare_result.LESS
		elif self.interval > interval:
			return self.compare_result.GREATER
		else:
			return self.compare_result.EQUAL