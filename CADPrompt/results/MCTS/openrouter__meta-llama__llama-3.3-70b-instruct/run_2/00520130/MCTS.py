from cadquery import cq

# Step 1: Sketch a rectangle in the X-Y plane with dimensions 1.05 units in length and 0.375 units in width.
rect = cq.Workplane("XY").rect(1.05, 0.375)

# Step 2: Extrude the sketched rectangle along the Z-axis to a height of 0.9 units.
main_rect = rect.extrude(0.9)

# Step 3: Create two sketches of smaller rectangles with dimensions 0.6 units in length and 0.15 units in width, and attach these sketches to the left and right sides of the initial rectangle.
small_rect1 = cq.Workplane("XY").rect(0.6, 0.15).translate((0.225, -0.075))
small_rect2 = cq.Workplane("XY").rect(0.6, 0.15).translate((0.225, 0.075))

# Step 4: Extrude the smaller rectangles along the Z-axis in the opposite direction to a height of 0.9 units, creating the grooves on the left and right sides of the main rectangle.
groove1 = small_rect1.extrude(-0.9)
groove2 = small_rect2.extrude(-0.9)

# Combine all the operations into a single workflow
result = main_rect.union(groove1).union(groove2)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")