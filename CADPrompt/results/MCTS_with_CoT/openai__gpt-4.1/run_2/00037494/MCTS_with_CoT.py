import cadquery as cq
outer_length = 0.23077
pipe_height = 0.75
padding = 0.023077
inner_length = 0.18462
pipe = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(outer_length, outer_length)
    .extrude(pipe_height)
)
pipe = (
    pipe
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_length)
    .cutBlind(-pipe_height)
)
pipe.val().exportStl("MCTS_with_CoT.stl")