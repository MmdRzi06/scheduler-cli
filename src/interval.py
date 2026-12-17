from datetime import time
from enum import Enum

class interval:
	def __init__(self, start_hr: int, start_min: int, end_hr: int, end_min: int) -> None:
		self._start: time = time(start_hr, start_min)
		self._end: time = time(end_hr, end_min)
		if (self._end <= self._start):
			raise ValueError(f"incorrect interval: [{str(self)}]")

	@property
	def start(self) -> time:
		return self._start

	@property
	def end(self) -> time:
		return self._end

	class comparison_result(Enum):
		AFTER = 1
		SAME = 2
		BEFORE = 3
		OVERLAP = 4

	def compare(self, other: interval) -> interval.comparison_result:
		if self._start >= other._end:
			return self.comparison_result.BEFORE
		elif self._start == other._start and self._end == other._end:
			return self.comparison_result.SAME
		elif self._end <= other._start:
			return self.comparison_result.AFTER
		else:
			return self.comparison_result.OVERLAP

	def __str__(self) -> str:
		return f"{self._start.strftime("%H:%M")}-{self._end.strftime("%H:%M")}"