import cadquery as cq
# Dimensions
outer_size = 0.23077
inner_padding = 0.023077
extrude_len = 0.75
inner_size = outer_size - 2 * inner_padding
# Create outer square in XZ plane (workplane 'YZ'), centered at origin
result = (
    cq.Workplane('YZ')
    .rect(outer_size, outer_size)
    .extrude(extrude_len, both=False, combine=True)
)
# Create inner square for the hole, in the same plane, centered
result = (
    result.faces('>Y').workplane(centerOption="CenterOfMass")
    .rect(inner_size, inner_size)
    .cutBlind(-extrude_len)
)
result.val().exportStl("MCTS_with_Const.stl")