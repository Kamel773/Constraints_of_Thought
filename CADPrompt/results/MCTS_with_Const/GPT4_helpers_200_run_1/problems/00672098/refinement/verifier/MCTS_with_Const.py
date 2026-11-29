import cadquery as cq
# Dimensions
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
extrude_height = 0.01

# Start with the base
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# Dimensions of cutout
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin

# The cutout is centered in X, and shifted down in Y by margin/2 so that the margin at the top is margin, and bottom is 0
cutout_center_y = -(base_width/2 - margin - cutout_width/2)

# Subtract the inner rectangle to make the U shape
result = result.faces('>Z').workplane().center(0, cutout_center_y).rect(cutout_length, cutout_width, centered=True).cutBlind(-base_height)

# Extrude the resulting U shape upward by extrude_height
result = result.faces('>Z').workplane().offset2D(0).rect(base_length, base_width).extrude(extrude_height)

result.val().exportStl('MCTS_with_Const.stl')
