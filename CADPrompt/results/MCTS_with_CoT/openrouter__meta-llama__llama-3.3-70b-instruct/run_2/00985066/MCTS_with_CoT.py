import cadquery as cq
workplane = cq.Workplane('XY')
U_shape = workplane.rect(0.35, 0.05).extras(
    workplane.rect(0.3, 1.175).translate((0.025, 0))
).extras(
    workplane.rect(0.35, 0.05).translate((1.15, 0))
)
table = U_shape.extrude(0.725).union(U_shape.translate((0, 0, 0.725)).rect(0.3, 1.175).translate((0.025, 0)).extrude(0.025))
table.val().exportStl("MCTS_with_CoT.stl")