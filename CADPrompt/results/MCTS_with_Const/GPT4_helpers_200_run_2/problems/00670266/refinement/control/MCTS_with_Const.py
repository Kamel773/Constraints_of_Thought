import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_diameter = 0.195965
hole_offset_left = 0.228625
half_length = length / 2
half_width = width / 2
wp = cq.Workplane('XY').rect(length, width)
profile = wp.extrude(height)
top_z = height
# Apply fillet to the top face's outer edges
profile = profile.faces('>Z').edges().fillet(fillet_radius)
hole_x = -half_length + hole_offset_left
hole_y = half_width - fillet_radius - hole_diameter / 2
result = profile.faces('>Z').workplane().center(hole_x, hole_y).hole(hole_diameter)
result.val().exportStl('MCTS_with_Const.stl')