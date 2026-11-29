from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_plate = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.0255)

# Step 2: Calculate the position of the smaller rectangle to center it within the base plate.
smaller_length = 0.12
smaller_width = 0.24
smaller_height = 0.0255
center_x = (1.5 - smaller_length) / 2
center_y = (1.5 - smaller_width) / 2

# Step 3: Create the smaller empty rectangle at the calculated center position.
smaller_rect = cq.Workplane("XY").rect(smaller_length, smaller_width).extrude(smaller_height).translate((center_x, center_y, 0))

# Step 4: Perform a Boolean subtraction to remove the smaller rectangle from the base plate, creating the desired empty space.
result = base_plate.cut(smaller_rect)

# Export the result as an STL file
result.val().exportStl("Const.stl")