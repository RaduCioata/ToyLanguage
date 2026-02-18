
import os

class Repository:
    def __init__(self, log_file_path):
        self.programs = []
        self.log_file_path = log_file_path
        # Clear log file on init
        open(log_file_path, 'w').close()

    def add_program(self, program):
        self.programs.append(program)

    def get_all_programs(self):
        return self.programs

    def set_programs_list(self, programs):
        self.programs = programs

    def log_prg_state(self, program):
        with open(self.log_file_path, 'a') as f:
            f.write(str(program))
            f.write("\n")
