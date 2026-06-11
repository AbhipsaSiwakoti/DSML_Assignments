# Create a tuple of your favorite colors and print it. 
# Check if a certain color is present in the tuple and print the result.

colors = ("Red", "Blue", "Green", "Yellow", "Pink")
print(colors)
color_to_check = input("Enter a color to check: ")
if color_to_check in colors:
    print(f"{color_to_check} is present in the tuple.")
else:
    print(f"{color_to_check} is not present in the tuple.")


