import sys

def is_safe(levels):
    increasing = None
    for i in range(len(levels) - 1):
        level0 = levels[i]
        level1 = levels[i+1]
        diff = level1 - level0

        if (abs(diff) == 0) or (abs(diff) > 3):
            return False

        if increasing == None:
            increasing = diff > 0
            continue

        if increasing != (diff > 0):
            return False

    return True

if __name__ == "__main__":
    num_safe = 0
    for line in sys.stdin:
        stripped_line = line.rstrip('\\n')
        levels_str = stripped_line.split(" ")
        levels = [int(level) for level in levels_str]

        if is_safe(levels):
            num_safe += 1
            continue

        # There's a more convoluted way to allow removing a level
        # without looping through each one, but this way is far simpler
        for i in range(len(levels)):
            new_levels = levels[:i] + levels[i+1:]
            if is_safe(new_levels):
                num_safe += 1
                break

    print(num_safe)