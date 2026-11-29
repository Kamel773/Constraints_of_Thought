import cadquery as cq
# Dimensions
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
# Create base
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Calculate inner cutout dimensions
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin
# Position the cutout: centered in X, shifted in Y to leave margin at top
cutout_center_y = (margin - (base_width - margin) / 2)
# Cut the rectangle from the top face
result = result.faces('>Z').workplane().center(0, cutout_center_y).rect(cutout_length, cutout_width).cutBlind(-base_height)
result.val().exportStl("MCTS_with_CoT.stl")