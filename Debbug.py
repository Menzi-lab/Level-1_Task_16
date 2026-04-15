

# Task 16: Hypothesis driven debugging with the stack trace

# Step 1: Make observations.
# Step 2: Question the code.
# Step 3: Form a hypothesis.
# Step 4: Make a prediction.
# Step 5: Test the hypothesis.

def counting_colour(colours):

    count_red = 0
    count_blue = 0
    count_green = 0 

    colour_split = colours.split(", ")

    for colour in colour_split:
        if colour == "red":
            count_red += 1
        elif colour == "blue":
            count_blue += 1
        elif colour == "green":
            count_green += 1    

    return f"Red Count = {count_red}, Blue Count = {count_blue}, Green Count = {count_green}"

print(counting_colour("red,blue,green,red,blue,red"))  # Output: Red Count = 3, Blue Count = 2, Green Count = 1 

