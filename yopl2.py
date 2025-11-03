red_primary = 240
green_primary = 100
blue_primary = 70
square_color = (red_primary, green_primary, blue_primary)

for index in range(len(square_color)):
    print(f"The primary at index {index} is {square_color[index]}")

for primary in square_color:
    print(f"The primary at index {primary} is {primary}")

for idx, primary in enumerate(square_color):
    if idx == 0
        print(f"The red primary at index {idx} is {primary}"
    elif idx == 1
        print(f"The green primary at index {idx} is {primary}")