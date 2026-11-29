import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625
y_top = width / 2
top_left = (-length / 2, y_top)
top_right = (length / 2, y_top)
wp = cq.Workplane('XY').rect(length, width).extrude(height)
profile = wp.edges('|Z').fillet(fillet_radius)
hole_x = -length / 2 + cutout_offset_left
hole_y = width / 2 - fillet_radius
result = profile.faces('>Z').workplane().center(hole_x, hole_y).hole(cutout_diameter)
result.val().exportStl("MCTS_with_Const.stl")