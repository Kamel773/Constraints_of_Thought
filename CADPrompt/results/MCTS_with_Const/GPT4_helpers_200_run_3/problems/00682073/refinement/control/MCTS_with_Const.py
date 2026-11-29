import cadquery as cq
# Dimensions
base_length = 0.75
base_width = 0.5
base_height = 0.75
slot_length = 0.25
slot_width = 0.5
slot_height = 0.25
# Create base block
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# The top face ("+Z") is at z = +0.75/2 = 0.375
# The slot should be centered left-to-right (x), full width (y), and aligned with the top face (z)
# On the top face, center the slot in x (centerOption defaults to CenterOfMass)
# Cut downward by slot_height (negative direction from top face)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").rect(slot_length, slot_width).cutBlind(-slot_height)
# Export STL
result.val().exportStl("MCTS_with_Const.stl")
