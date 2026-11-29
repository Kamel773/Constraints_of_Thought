import cadquery as cq
# Dimensions
rect_length = 0.848067
rect_width = 0.197368
small_end_diam = 0.157782
large_end_diam = 0.196626
hole_diam = 0.094737
thickness = 0.04
# Center positions for circles
half_len = rect_length / 2
half_width = rect_width / 2
# Small circle center (at -X)
small_circle_center = (-half_len, 0)
# Large circle center (at +X)
large_circle_center = (half_len, 0)
# Start sketch
wp = cq.Workplane("XY")
# Draw rectangle (centered at origin)
wp = wp.moveTo(-half_len, -half_width).lineTo(half_len, -half_width).lineTo(half_len, half_width).lineTo(-half_len, half_width).close()
# Add small circle at left end
temp = wp.moveTo(*small_circle_center).circle(small_end_diam/2)
# Add large circle at right end
temp = temp.moveTo(*large_circle_center).circle(large_end_diam/2)
# Extrude
solid = temp.extrude(thickness)
# Cut hole in small end
solid = solid.faces("<X").workplane(centerOption="CenterOfMass").center(0,0).hole(hole_diam)
# Cut hole in large end
solid = solid.faces(">X").workplane(centerOption="CenterOfMass").center(0,0).hole(hole_diam)
# Export
solid.val().exportStl("MCTS_with_CoT.stl")