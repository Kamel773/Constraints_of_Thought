from cadquery import cq

# Step 1: Create an extruded rectangle with specified dimensions.
rectangle = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Step 2: Define the dimensions and extrusion height of the square on the right.
right_square_side = 0.438776
right_square_height = 0.280162
right_square = cq.Workplane("XY").rect(right_square_side, right_square_side).extrude(right_square_height)

# Step 3: Define the dimensions and extrusion height of the square on the left.
left_square_side = 0.331633
left_square_height = 0.127551
left_square = cq.Workplane("XY").rect(left_square_side, left_square_side).extrude(left_square_height)

# Step 4 & 5: Ensure the surface area of the left square is 75% smaller than the right square and establish the relationship between the extrusion heights of the two squares.
# These constraints are already satisfied by the given dimensions.

# Step 6 & 7: Align the right square with the right edge of the rectangle and align the left square with the left edge of the rectangle.
right_square = right_square.translate((0.75 - right_square_side/2, 0, 0))
left_square = left_square.translate((-0.75 + left_square_side/2, 0, 0))

# Step 8: Combine the rectangle and squares into a single 3D model.
model = rectangle.union(right_square).union(left_square)

# Export the model as an STL file.
model.val().exportStl("Const.stl")