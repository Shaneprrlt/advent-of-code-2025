
def get_instructions(commands: list) -> None:

    num_zeros = 0
    dial = 50

    for command in commands:
        if (len(command)) == 0:
            continue

        direction = command[0]
        steps = int(command[1:])

        if direction == 'L':
            dial -= steps
        elif direction == 'R':
            dial += steps

        if dial % 100 == 0:
            num_zeros += 1

    print("----------- No Click Instructions: ---------")
    print(f"final position: {dial % 100}")
    print(f"num zeros: {num_zeros}")
    print("\n\n")

def get_instructions_with_click(commands: list) -> None:

    num_zeros = 0
    num_zero_clicks = 0
    dial = 50
    dial_mod = 50

    for command in commands:
        if (len(command)) == 0:
            continue

        direction = command[0]
        steps = int(command[1:])

        for i in range(0, steps):
            if direction == 'L':
                dial -= 1
                dial_mod -= 1
                dial_mod = dial_mod % 100
                if dial_mod == 0:
                    num_zero_clicks += 1

            elif direction == 'R':
                dial += 1
                dial_mod += 1
                dial_mod = dial_mod % 100
                if dial_mod == 0:
                    num_zero_clicks += 1


        # if direction == 'L':
        #     dial -= steps
        # elif direction == 'R':
        #     dial += steps

        # if dial % 100 == 0:
        #     num_zeros += 1

    print("----------- Click Instructions: ---------")
    print(f"final position: {dial % 100}")
    print(f"num zeros: {num_zero_clicks}")
    print("\n\n")


file = open("input.txt", "rt")
data = file.read()
commands = data.split("\n")
get_instructions(commands)
get_instructions_with_click(commands)


