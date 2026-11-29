import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.15 units on the XY plane
circle = cq.Workplane("XY").circle(0.15 / 2)

# Step 2: Extrude the sketched circle to a height of 0.0375 units
cylinder = circle.extrude(0.0375)

# Step 3: Create and position the rectangle
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625

# Calculate the rectangle's center position relative to the cylinder
# The rectangle is placed so that one of its short edges (width) is tangent to the cylinder's top edge at y = (cylinder_diameter/2)
# The rectangle's center y = (cylinder_diameter/2) + (rect_width/2)
rect_center_y = (0.15 / 2) + (rect_width / 2)
rect_center_z = 0.0375 - (rect_height / 2)

rectangle = (
    cq.Workplane("XY")
    .center(0, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
    .translate((0, 0, rect_center_z))
)

# Combine cylinder and rectangle
thermometer = cylinder.union(rectangle)

# Rotate for proper orientation (e.g., so thermometer lies along X axis)
thermometer = thermometer.rotate((0,0,0), (0,0,1), 90)

thermometer.val().exportStl("MCTS_with_CoT.stl")