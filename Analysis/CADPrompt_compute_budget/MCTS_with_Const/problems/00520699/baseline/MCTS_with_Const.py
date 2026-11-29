import cadquery as cq
# Parameters
circle_dia = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625
# Draw circle and extrude to form the bulb
base = cq.Workplane('XY').circle(circle_dia/2).extrude(circle_height)
# Position the rectangle so that its long edge aligns with the top edge of the cylinder
# The rectangle is placed so that its long edge starts at the circle's outer edge (along X)
# The rectangle should be centered along Y relative to the circle
rect_x_offset = circle_dia/2  # rectangle start at the rightmost edge of the circle
rect_y_offset = 0  # centered
rect_z_offset = circle_height - rect_height/2  # top of cylinder, but rectangle is extruded above and below
rect = (cq.Workplane('XY')
        .workplane(offset=circle_height)
        .transformed(offset=(rect_x_offset + rect_length/2, rect_y_offset, 0))
        .rect(rect_length, rect_width)
        .extrude(rect_height, both=True))
# Combine base and rectangle
result = base.union(rect)
# Rotate so that thermometer is oriented with the rectangle pointing up (along Z)
result = result.rotate((0,0,0),(1,0,0),90)
# Export
result.val().exportStl("MCTS_with_Const.stl")