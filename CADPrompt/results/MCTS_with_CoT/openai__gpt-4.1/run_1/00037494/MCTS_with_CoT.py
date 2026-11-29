import cadquery as cq
outer_size = 0.23077
pipe_length = 0.75
inner_padding = 0.023077
inner_size = outer_size - 2 * inner_padding
result = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(outer_size, outer_size)
    .extrude(pipe_length, both=False)
)
result = (
    result.faces('<Y').workplane(centerOption='CenterOfMass')
    .rect(inner_size, inner_size)
    .cutBlind(-pipe_length)
)
result.val().exportStl('MCTS_with_CoT.stl')