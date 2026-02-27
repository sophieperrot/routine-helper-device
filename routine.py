#!/usr/bin/env python3

from time import time

class Routine:
	
	def __init__(self, routine: list):
		self.routine = routine
		self.routine_length = len(routine)
		self.current_idx = 0
		self.current_step = routine[0]
		self.start_time = time()
		
	def next_step(self):
		self.current_idx += 1
		if self.current_idx == self.routine_length:
			return "Routine finished!"
		self.start_time = time()
		return self.routine[self.current_idx]
