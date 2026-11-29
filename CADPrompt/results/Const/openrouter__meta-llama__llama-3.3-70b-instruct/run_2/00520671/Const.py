from cadquery import cq

# Step 1: Create the first cylinder
radius_1 = 0.75  # diameter_1 / 2
height_1 = 0.06
cylinder_1 = cq.Workplane("XY").circle(radius_1).extrude(height_1)

# Step 2: Create the second cylinder
radius_2 = 0.375  # diameter_2 / 2
height_2 = 0.375
cylinder_2 = cq.Workplane("XY").circle(radius_2).extrude(height_2)

# Step 3: Create the rectangle
length_rect = 0.21
width_rect = 0.45
rectangle = cq.Workplane("XY").rect(length_rect, width_rect).extrude(height_1)

# Step 4: Position the rectangle on the right side of the second cylinder
# Calculate the position of the rectangle based on the given constraints
x_pos = radius_1 - radius_2 + length_rect / 2 + 0.12
y_pos = 0
z_pos = 0
rectangle = rectangle.translate((x_pos, y_pos, z_pos))

# Step 5: Perform the subtraction of the rectangle from the first cylinder to get the final object
result = cylinder_1 - rectangle
result.val().exportStl("Const.stl")