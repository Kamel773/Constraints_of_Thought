import cadquery as cq
# Outer dimensions
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
inner_length = length - 2 * padding
inner_width = width - 2 * padding
# Step 1: Create solid rectangular prism
result = cq.Workplane("XY").box(length, width, height)
# Step 2: Hollow out with internal padding (cut inner rectangle from top face)
result = result.faces("+Z").workplane().rect(inner_length, inner_width).cutBlind(-height)
# Step 3: Rotate 90 deg around X axis
result = result.rotate((0, 0, 0), (1, 0, 0), 90)
result.val().exportStl("MCTS_with_Const.stl")