import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625  # Slightly less than the cylinder

# 1. Create the cylinder bulb (thermometer base)
bulb = (
    cq.Workplane('XY')
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# 2. Position rectangle at the top edge of the cylinder, so one short edge aligns
# The rectangle will be placed such that its Y center aligns with the cylinder center,
# its Z base is at the top of the bulb, and its -X short edge aligns with the bulb's outer edge
bulb_radius = circle_diameter / 2
rect_center_x = bulb_radius + (rect_length / 2)
rect_center_y = 0
rect_center_z = circle_height

stem = (
    cq.Workplane('XY')
    .workplane(offset=rect_center_z)
    .transformed(offset=(rect_center_x, rect_center_y, 0))
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# 3. Combine bulb and stem
thermometer = bulb.union(stem)

# 4. Rotate for proper orientation (thermometer stem pointing up the Y axis)
thermometer = thermometer.rotate((0,0,0), (0,0,1), 90)

thermometer.val().exportStl("MCTS_with_CoT.stl")