# Group Name: The Abstraction Layer
# Course: CS361 - Software Engineering I
# Assignment: Assignment 9: Big Pool Implementation
# Due Date: 8/10/2026

import time

while True:
    try:
        with open("list_counter.txt", "r") as file:
            items = file.read().splitlines()
            time.sleep(0.5)

        if items and "COUNT_DONE" not in items:
            total_count = len(items)       # Counts the number of items in the list.

            with open("list_counter.txt", "w") as file:
                file.write("COUNT_DONE\n") # Sends back Count Done back to program.
                file.write(str(total_count) + "\n") # Appends the final integer count below.
    except FileNotFoundError:
        # If the file is deleted, safely skip and do not crash
        pass
    time.sleep(0.1)