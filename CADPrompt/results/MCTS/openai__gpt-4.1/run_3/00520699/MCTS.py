import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625

# Step 1 & 2: Create the base circle and extrude to cylinder
thermometer = (
    cq.Workplane('XY')
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# Step 3: Add the long rectangle (stem) at the top edge of the cylinder
# Place rectangle so that its width aligns with the circle's diameter, and its length extends away from the circle
# The rectangle's bottom face sits flush with the top of the cylinder
# Position rectangle so that one of its short edges is tangent to the circle
rect_offset_x = circle_diameter / 2   # Move rectangle along X so that it starts at the circle's edge
rect_offset_z = circle_height         # Place rectangle on top of the cylinder

thermometer = (
    thermometer.union(
        cq.Workplane('XY')
        .transformed(offset=(rect_offset_x, 0, rect_offset_z))
        .box(rect_length, rect_width, rect_height, centered=(False, True, False))
    )
)

# Optional: Rotate entire assembly for proper orientation (assume rotate 90 deg about X so stem points up)
thermometer = thermometer.rotate((0,0,0), (1,0,0), 90)

# Export as STL
thermometer.val().exportStl("MCTS.stl")