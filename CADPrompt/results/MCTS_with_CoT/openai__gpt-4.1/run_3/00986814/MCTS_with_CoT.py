import cadquery as cq
# Create base rectangle
length = 0.25
width = 0.75
height = 0.02
cyl_dia = 0.07
cyl_radius = cyl_dia / 2
cyl_height = 0.04
# Start on XY plane, center at (0,0)
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Determine positions for the two cylinders: on one end, side by side, adjacent to the short edge
# Place cylinders along the width, at one end of the length
# Offset from the length edge so the centers are cyl_radius from the end; side by side along width
cyl_x = -length / 2 + cyl_radius
spacing = cyl_dia + 0.01
first_cyl_y = - (cyl_dia / 2)
second_cyl_y = (cyl_dia / 2)
# Both cylinders sit on top face, so start at (cyl_x, first_cyl_y, height) and (cyl_x, second_cyl_y, height)
result = result.faces('>Z').workplane()
result = result.pushPoints([(cyl_x, -cyl_radius), (cyl_x, cyl_radius)]).circle(cyl_radius).extrude(cyl_height)
result.val().exportStl("MCTS_with_CoT.stl")