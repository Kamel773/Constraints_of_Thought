import cadquery as cq
base_length = 1.125
base_width = 1.5
base_height = 0.06
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
result = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)
result.val().exportStl("MCTS_with_CoT.stl")