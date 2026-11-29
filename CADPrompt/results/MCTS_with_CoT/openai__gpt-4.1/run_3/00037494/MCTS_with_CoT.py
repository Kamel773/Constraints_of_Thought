import cadquery as cq
outer_size = 0.23077
inner_padding = 0.023077
inner_size = outer_size - 2 * inner_padding
height = 0.75
pipe = (
    cq.Workplane('YZ')
    .center(0, 0)
    .rect(outer_size, outer_size)
    .extrude(height)
)
pipe = (
    pipe.faces('>Y')
    .workplane(origin=(0, 0, 0))
    .center(0, 0)
    .rect(inner_size, inner_size)
    .cutBlind(-height)
)
pipe.val().exportStl("MCTS_with_CoT.stl")