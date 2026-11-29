import cadquery as cq

# Dimensions
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275
rect_extrude = 0.2375

# 1. Create the base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)

# 2. On the top face, cut a shallow pocket for the rectangle shape
result = result.faces('>Z').workplane().center(0, 0).rect(rect_width, rect_length).cutBlind(-rect_height)

# 3. On the bottom of this pocket, extrude the rectangle up by rect_extrude (so total rectangle height is rect_height + rect_extrude)
result = result.faces('>Z').workplane().center(0, 0).rect(rect_width, rect_length).extrude(rect_extrude)

result.val().exportStl("MCTS_with_Const.stl")
