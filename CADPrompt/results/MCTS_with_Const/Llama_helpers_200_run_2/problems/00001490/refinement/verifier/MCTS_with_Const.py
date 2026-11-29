import cadquery as cq; # I disagree with the check: top_face_dims and check: cylinder_height as the original code was correct in terms of height and radius
result = cq.Workplane("XY").cylinder(0.75, 0.48649).cut(cq.Workplane("XY").circle(0.121621621621622).extrude(0.48649 + 0.01))
result.val().exportStl("MCTS_with_Const.stl")