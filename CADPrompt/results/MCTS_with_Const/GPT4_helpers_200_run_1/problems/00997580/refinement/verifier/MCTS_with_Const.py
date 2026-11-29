import cadquery as cq
# Base block dimensions
length = 1.125
width = 1.5
height = 0.06
# Slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
# Create base block
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Centered slot on top face
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(slot_length, slot_width).cutBlind(-slot_depth)
result.val().exportStl("MCTS_with_Const.stl")
