import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)
result.val().exportStl("MCTS_with_Const.stl")