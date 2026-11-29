import cadquery as cq
cyl_dia = 1.31858
cyl_height = 0.468766
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
cylinder = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height).translate((0, 0, cyl_height/2 + prism_height/2))
result = cylinder.union(prism)
result.val().exportStl("MCTS_with_CoT.stl")