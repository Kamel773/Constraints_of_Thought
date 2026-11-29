import cadquery as cq
outer_length = 0.1875
outer_width = 0.1875
height = 0.75
padding = 0.014063
result = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .extrude(height)
    .shell(-padding)
    .rotate((1,0,0), (0,0,0), 90)
)
result.val().exportStl("MCTS_with_CoT.stl")