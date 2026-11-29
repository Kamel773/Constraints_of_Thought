import cadquery as cq
# Base dimensions
length = 1.125
width = 1.5
height = 0.06
# Slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
# Create the base solid
result = cq.Workplane("XY").box(length, width, height)
# Cut the slot, centered on the top face
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0, 0).rect(slot_length, slot_width).cutBlind(-slot_depth)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")