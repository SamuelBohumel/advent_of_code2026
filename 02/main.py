import os
from operator import index

from loguru import logger

def task_1(color_pattern, robot_program) -> int:
    colors = list(color_pattern)
    #logger.debug(colors)
    position = 0
    step_counter = 0
    for step in robot_program:
        position = (position + 1) % len(colors)
        step_counter += 1
        while colors[position] != step:
            step_counter += 1
            position = (position + 1) % len(colors)
    return step_counter

def find_furthest_color(color_pattern, program, current) -> int:
    # logger.debug(f"{color_pattern} | {position}")
    index_position = color_pattern.index(current)
    for i in range(0, len(color_pattern)):
        search_position = (index_position - i) % len(color_pattern)
        # logger.debug(search_position)
        if color_pattern[search_position] in program:
            return program.index(color_pattern[search_position])


def task_2(color_pattern, robot_program) -> int:
    robot_program = list(robot_program)
    rearranged_program = []
    current = "r"
    while len(robot_program) != 0:
        search_position = find_furthest_color(color_pattern, robot_program, current)
        # logger.debug(f"{color_pattern} | {robot_program} | {rearranged_program} | search_position: {search_position}")
        rearranged_program.append(robot_program[search_position])
        current = robot_program[search_position]
        robot_program.remove(robot_program[search_position])
    # logger.info(f"rearanged: {rearranged_program}")
    return task_1(color_pattern, rearranged_program)

def main():
    task_input = None
    file_path = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(file_path, "input1.txt"), "r") as f:
        task_input = f.readlines()
        task_input = [row.strip() for row in task_input]

    color_pattern = "roygbv"
    robot_program = task_input[0]
    # logger.info(line)
    task1 = task_1(color_pattern, robot_program)
    logger.info(task1)
    task2 = task_2(color_pattern, robot_program)
    logger.info(task2)

if __name__ == "__main__":
    main()