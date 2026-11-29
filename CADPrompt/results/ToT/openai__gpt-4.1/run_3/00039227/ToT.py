import cadquery as cq

# Parameters
cyl_dia = 1.27949
cyl_height = 1  # arbitrary height
rect_length = 0.787604
rect_width = 0.506095

# Create cylinder
result = cq.Workplane('XY').circle(cyl_dia/2).extrude(cyl_height)

# Cut rectangle through the cylinder (centered)
result = result.cut(
    cq.Workplane('XY')
    .center(0, 0)
    .rect(rect_length, rect_width)
    .extrude(cyl_height)
)

# Export STL
result.val().exportStl('ToT.stl')