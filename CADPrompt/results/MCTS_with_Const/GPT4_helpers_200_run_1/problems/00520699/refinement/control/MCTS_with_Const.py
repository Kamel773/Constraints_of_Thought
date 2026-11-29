import cadquery as cq
base_diameter = 0.15
base_height = 0.0375
rectangle_length = 0.691425
rectangle_width = 0.093715
rectangle_height = 0.02625
# Create the base cylinder
thermometer = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# The rectangle should be slightly less tall than the cylinder and sit with its width aligned to the cylinder's diameter, extending from the top edge
# Place the rectangle so its short face is tangent to the cylinder's edge, sitting on the same base plane as the cylinder
rect_origin_x = (base_diameter / 2) + (rectangle_length / 2)
rect_origin_y = 0
rect_origin_z = 0
thermometer = thermometer.union(
    cq.Workplane('XY')
    .transformed(offset=(rect_origin_x, rect_origin_y, rect_origin_z))
    .box(rectangle_length, rectangle_width, rectangle_height, combine=True)
)
# Rotate the assembly about the Y axis by 90 degrees, so the thermometer body points along Z after rotation
thermometer = thermometer.rotate((0,0,0), (0,1,0), 90)
result = thermometer
result.val().exportStl("MCTS_with_Const.stl")
