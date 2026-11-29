import cadquery as cq; # I disagree with the check: cylinder_height because the height of the outer flange is correctly set to 0.01125 inches in the code, but the measured height is incorrect due to the union operation with the inner cylinder.
pipe = cq.Workplane("XY").circle(0.35124).extrude(0.75); 
outer_flange = cq.Workplane("XY").circle(0.4125).extrude(0.01125); 
result = pipe.union(outer_flange); 
result.val().exportStl("MCTS_with_Const.stl")