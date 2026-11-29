import cadquery as cq

# Parameters
diameter = 0.15
cyl_height = 0.0375
rect_len = 0.691425
rect_wid = 0.093715
rect_height = 0.02625

# 1. Make the cylinder (thermometer bulb)
thermometer = (
    cq.Workplane('XY')
    .circle(diameter/2)
    .extrude(cyl_height)
)

# 2. Add the rectangle (stem)
# The rectangle is positioned so that one of its short edges is tangent to the top of the cylinder.
# Since the cylinder is centered at (0,0), and the rectangle extends in +X direction.
# Rectangle center X = (diameter / 2) + (rect_len / 2)
rect_x = (diameter / 2) + (rect_len / 2)
rect_y = 0
rect_z = cyl_height  # place on top of the cylinder
thermometer = (
    thermometer.union(
        cq.Workplane('XY')
        .center(rect_x, rect_y)
        .rect(rect_len, rect_wid)
        .extrude(rect_height)
    )
)

# 3. Optional: Rotate for proper orientation (e.g., so the thermometer is vertical along Y-axis)
# Let's rotate so the stem points up along Y (rotate -90 deg about Z)
thermometer = thermometer.rotate((0,0,0), (0,0,1), -90)

# 4. Export
thermometer.val().exportStl('ToT.stl')