import cadquery as cq
# Base solid dimensions
length = 1.125
width = 1.5
height = 0.06
# Slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
# Create base solid
result = cq.Workplane('XY').box(length, width, height)
# Cut slot on top face
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, 0).rect(slot_length, slot_width, centered=True).cutBlind(-slot_depth)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")