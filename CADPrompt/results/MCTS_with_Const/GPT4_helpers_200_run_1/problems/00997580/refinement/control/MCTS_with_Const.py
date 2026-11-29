import cadquery as cq
length = 1.125
width = 1.5
height = 0.06
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
result = cq.Workplane('XY').rect(length, width).extrude(height)
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(slot_length, slot_width).cutBlind(-slot_depth)
result.val().exportStl("MCTS_with_Const.stl")