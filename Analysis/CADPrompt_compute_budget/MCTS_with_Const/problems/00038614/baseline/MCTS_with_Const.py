import cadquery as cq
outer_length = 1.5
padding = 0.17649
extrude_height = 0.00265
inner_length = outer_length - 2 * padding
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_length)
    .rect(inner_length, inner_length)
    .extrude(extrude_height)
)
result.val().exportStl("MCTS_with_Const.stl")