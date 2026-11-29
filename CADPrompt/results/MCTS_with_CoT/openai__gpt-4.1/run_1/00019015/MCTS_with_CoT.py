import cadquery as cq
cyl_height = 0.468766
diameter = 1.31858
cyl = cq.Workplane('XY').circle(diameter/2).extrude(cyl_height)
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
prism_z = cyl_height/2 + prism_height/2
prism = cq.Workplane('XY').box(prism_length, prism_width, prism_height).translate((0, 0, prism_z))
result = cyl.union(prism)
result.val().exportStl("MCTS_with_CoT.stl")