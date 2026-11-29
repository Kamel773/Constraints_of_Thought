import cadquery as cq

thickness = 0.03
rect_length = 0.848067
rect_width = 0.197368
left_circ_dia = 0.157782
right_circ_dia = 0.196626
hole_dia = 0.094737

left_x = -rect_length/2
right_x = rect_length/2
left_rad = left_circ_dia/2
right_rad = right_circ_dia/2

# Rectangle
main_shape = cq.Workplane('XY').rect(rect_length, rect_width).extrude(thickness)
# Circles at both ends - extruded
left_circle = cq.Workplane('XY').moveTo(left_x, 0).circle(left_rad).extrude(thickness)
right_circle = cq.Workplane('XY').moveTo(right_x, 0).circle(right_rad).extrude(thickness)
# Union of rectangle and circles (profile)
profile = main_shape.union(left_circle).union(right_circle)
# Holes in the faces at specified points
result = profile.faces('>Z').workplane().pushPoints([(left_x, 0), (right_x, 0)]).hole(hole_dia)
# Export to STL
result.val().exportStl('CoV.stl')