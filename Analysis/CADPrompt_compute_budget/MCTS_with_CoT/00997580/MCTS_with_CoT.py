import cadquery as cq
# Step 1: Create base rectangle sketch and extrude
base_length = 1.125
base_width = 1.5
base_height = 0.06
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Step 2: Centered slot on top face
slot = (result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth))
slot.val().exportStl("MCTS_with_CoT.stl")