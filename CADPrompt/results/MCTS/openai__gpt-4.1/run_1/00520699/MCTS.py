import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625

# 1. Create the base cylinder (bulb of the thermometer)
thermometer = (
    cq.Workplane("XY")
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# 2. Add the rectangle (stem of the thermometer)
# The rectangle is positioned so that one of its short edges (width) is tangent to the top edge of the cylinder.
# The rectangle should extend from the cylinder.

# Calculate the position: The rectangle sits on top of the cylinder, with its width aligned along Y and its length along X.
# The bottom short edge of the rectangle is tangent to the circle at X = circle_diameter / 2, Y = 0
# So, center of rectangle is at:
#   X = circle_diameter / 2 + rect_length / 2
#   Y = 0
#   Z = top of cylinder
rect_x = circle_diameter / 2 + rect_length / 2
rect_y = 0
rect_z = circle_height  # sits on top of the cylinder

thermometer = (
    thermometer.union(
        cq.Workplane("XY")
        .transformed(offset=(rect_x, rect_y, rect_z))
        .box(rect_length, rect_width, rect_height)
    )
)

# 3. Rotate the assembly for proper orientation (e.g., so the stem is vertical in Z)
# By default, stem is along X; rotate so stem is along Z
thermometer = thermometer.rotate((0,0,0), (0,1,0), -90)

# Export as STL
thermometer.val().exportStl("MCTS.stl")