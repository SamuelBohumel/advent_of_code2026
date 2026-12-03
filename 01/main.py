import os
from loguru import logger

def get_least_common(task_input):
    ids = {}
    for id in task_input:
        if id in ids.keys():
            ids[id] += 1
        else:
            ids[id] = 1
    #logger.info(ids)
    sortedids = sorted(ids.items(), key=lambda x: x[1], reverse=False)
    top3 = sortedids[:3]
    logger.info(top3)
    result = 1
    for i in top3:
        result *= int(i[0])
    return result

def get_most_common(task_input) -> int:
    ids = {}
    for id in task_input:
        if id in ids.keys():
            ids[id] += 1
        else:
            ids[id] = 1
    #logger.info(ids)
    sortedids = sorted(ids.items(), key=lambda x: x[1], reverse=True)
    top3 = sortedids[:3]
    logger.info(top3)
    result = 1
    for i in top3:
        result *= int(i[0])
    return result

def main():
    task_input = None
    file_path = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(file_path, "input1.txt"), "r") as f:
        task_input = f.readlines()
        task_input = [row.strip() for row in task_input]

    #logger.info(task_input)
    task1 = get_most_common(task_input)
    logger.info(task1)
    task2 = get_least_common(task_input)
    logger.info(task2)

if __name__ == "__main__":
    main()