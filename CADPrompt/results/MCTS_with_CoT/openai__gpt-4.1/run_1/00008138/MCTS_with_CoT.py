import cadquery as cq
outer_dia = 0.07812
inner_dia = 0.046741
height = 0.75
z_shift = height / 2
outer_cyl = cq.Workplane("XY").circle(outer_dia / 2).extrude(height)
hollow = outer_cyl.cut(cq.Workplane("XY").circle(inner_dia / 2).extrude(height))
result = hollow.translate((0, 0, z_shift))
result.val().exportStl("MCTS_with_CoT.stl")