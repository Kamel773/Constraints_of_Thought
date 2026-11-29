from cadquery import cq

# Step 1: Sketch a rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
rect = cq.Workplane("XY").rect(1.05, 0.375)

# Step 2: Extrude the sketched rectangle along the Z-axis to a height of 0.9 units.
main_rect = rect.extrude(0.9)

# Step 3: Create two sketches of smaller rectangles with dimensions 0.6 units in length and 0.15 units in width and attach them to the left and right sides of the initial rectangle.
small_rect_left = cq.Workplane("XY").rect(0.6, 0.15).translate((-0.525, -0.1875, 0))
small_rect_right = cq.Workplane("XY").rect(0.6, 0.15).translate((0.525, -0.1875, 0))

# Step 4: Extrude the two smaller rectangles along the Z-axis, but in the opposite direction, to create the grooves protruding outwards from the main rectangle.
groove_left = small_rect_left.extrude(-0.9)
groove_right = small_rect_right.extrude(-0.9)

# Combine all features into a single workflow
result = main_rect.union(groove_left).union(groove_right)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")