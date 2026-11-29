import cadquery as cq
# Dimensions
length = 0.448905
width = 0.75
extrude_depth = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015
# Calculate positions for holes (centered along length, symmetric along width)
hole_y_offset = (hole_width / 2) + (hole_spacing / 2)
# Outer block
wp = cq.Workplane('XY').center(0, 0)
wp = wp.rect(length, width)
# Add first rounded rectangle hole (top)
wp = wp.pushPoints([(0, hole_y_offset)])
wp = wp.slot2D(hole_length, hole_width, 0)
# Add second rounded rectangle hole (bottom, symmetric)
wp = wp.pushPoints([(0, -hole_y_offset)])
wp = wp.slot2D(hole_length, hole_width, 0)
# Extrude (the holes are cut automatically)
result = wp.extrude(extrude_depth)
result.val().exportStl("MCTS_with_CoT.stl")