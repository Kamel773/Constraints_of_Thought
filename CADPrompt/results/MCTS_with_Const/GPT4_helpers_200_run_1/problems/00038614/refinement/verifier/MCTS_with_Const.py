import cadquery as cq
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .rect(inner_length, inner_width, forConstruction=False)
    .extrude(height)
)
result.val().exportStl("MCTS_with_Const.stl")
