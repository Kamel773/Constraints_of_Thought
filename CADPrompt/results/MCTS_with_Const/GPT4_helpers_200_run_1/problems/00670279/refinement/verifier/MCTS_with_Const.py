import cadquery as cq
outer_diameter = 1.5
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction
height = 0.26068
result = (cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height))
result.val().exportStl("MCTS_with_Const.stl")