import cadquery as cq
height = 0.6
outer_diameter = 1.5
shell_thickness = 0.075
cyl = cq.Workplane("XY").circle(outer_diameter/2).extrude(height)
top_face = cyl.faces("+Z")
cyl_shelled = top_face.shell(-shell_thickness)
result = cyl_shelled.translate((0, 0, -height/2))
result.val().exportStl("MCTS_with_CoT.stl")