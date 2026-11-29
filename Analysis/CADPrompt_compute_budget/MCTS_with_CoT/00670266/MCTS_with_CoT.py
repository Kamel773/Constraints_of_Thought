import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Select vertical edges at the top face for filleting
result = result.edges('>Z and (|Y or |X)').fillet(fillet_radius)
cutout_x = -length/2 + cutout_offset_left
cutout_y = width/2 - fillet_radius - cutout_radius
result = result.faces('>Z').workplane().center(cutout_x, cutout_y).hole(cutout_diameter)
result.val().exportStl("MCTS_with_CoT.stl")