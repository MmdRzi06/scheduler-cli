from datetime import time
from enum import Enum

class interval:
	def __init__(self, start_hr: int, start_min: int, end_hr: int, end_min: int) -> None:
		self._start: time = time(start_hr, start_min)
		self._end: time = time(end_hr, end_min)
		if (self._end <= self._start):
			raise ValueError(f"incorrect interval: [{str(self)}]")

	def __str__(self) -> str:
		return f"{self._start.strftime("%H:%M")}-{self._end.strftime("%H:%M")}"

	def __eq__(self, other):
		return self._start < other._end and self._end >= other._start

	def __gt__(self, other):
		return self._start >= other._end

	def __lt__(self, other):
		return self._end < other._start