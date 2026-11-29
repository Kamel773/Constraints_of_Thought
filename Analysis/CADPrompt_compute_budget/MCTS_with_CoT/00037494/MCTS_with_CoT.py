import cadquery as cq
outer_length = 0.23077
outer_width = 0.23077
extrude_length = 0.75
inside_padding = 0.023077
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding
result = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(outer_length, outer_width)
    .extrude(extrude_length, both=False)
)
result = (
    result.faces("-Y").workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_width)
    .cutBlind(-extrude_length)
)
result.val().exportStl("MCTS_with_CoT.stl")