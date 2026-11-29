import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625

# Create the base cylinder (the 'bulb' of the thermometer)
thermometer = (
    cq.Workplane("XY")
    .circle(circle_diameter/2)
    .extrude(circle_height)
)

# Compute position for rectangle: tangent to the top edge of the cylinder on +Y side
# The rectangle should have one of its short sides (width) tangent to the circle.
# Place its lower face at Z = circle_height (top of cylinder)
# The rectangle's center Y position is (circle_diameter/2) + (rect_width/2)
rect_center_y = (circle_diameter/2) + (rect_width/2)
rect_center_z = circle_height + rect_height/2

# Add the 'stem' rectangle
thermometer = (
    thermometer.union(
        cq.Workplane("XY")
        .workplane(offset=circle_height)
        .transformed(offset=(0, rect_center_y, rect_height/2))
        .box(rect_length, rect_width, rect_height, centered=(False, True, True))
    )
)

# Optional: Rotate the assembly for 'proper orientation'
# Let's rotate so the bulb is at bottom and stem is vertical along Y axis
# (No rotation needed since it is already oriented as such)

# Export as STL
thermometer.val().exportStl("MCTS.stl")