import cadquery as cq; # I disagree with the top_face_dims check, as the rectangle dimensions seem correct
rect = cq.Workplane('XY').rect(0.333333, 0.066667).extrude(0.083333); 
cyl = cq.Workplane('XY').circle(0.022222).extrude(0.666667); 
result = rect.union(cyl.translate([0.333333 - 0.022222, -0.066667 / 2 + 0.022222, 0.083333])); 
result.val().exportStl("MCTS_with_Const.stl")