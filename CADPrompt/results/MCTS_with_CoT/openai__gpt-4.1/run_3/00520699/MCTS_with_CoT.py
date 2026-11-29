import cadquery as cq
# Step 1: Sketch the circle with diameter 0.15 units
circle_diameter = 0.15
cylinder_height = 0.0375

# Step 2: Extrude the circle to form the cylinder
base = cq.Workplane("XY").circle(circle_diameter / 2).extrude(cylinder_height)

# Step 3: Rectangle dimensions and position
tube_length = 0.691425
tube_width = 0.093715
tube_height = 0.02625

# Align rectangle so its short edge touches the cylinder's top edge
# The rectangle will be placed so its -Y edge is coincident with the +Y edge of the circle
# Position: Rectangle center Y = (circle_diameter / 2) + (tube_width / 2)
rect_center_y = (circle_diameter / 2) + (tube_width / 2)
rect_center_x = 0
rect_center_z = cylinder_height  # Place on top of cylinder

# Build the rectangle (the "tube")
tube = (
    cq.Workplane("XY")
    .workplane(offset=rect_center_z)
    .center(rect_center_x, rect_center_y)
    .rect(tube_length, tube_width)
    .extrude(tube_height)
)

# Combine base and tube
thermometer = base.union(tube)

# Rotate for proper orientation (e.g., so the "tube" points upward along Z)
thermometer = thermometer.rotate((1, 0, 0), (0, 0, 0), 90)

thermometer.val().exportStl("MCTS_with_CoT.stl")