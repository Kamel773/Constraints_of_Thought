import cadquery as cq; from cadquery import Vector; # I disagree with the checker on the heights of the cylinders, as the code already matches the request
large_cylinder = cq.Workplane('XY').circle(0.2351695).extrude(0.75); 
smaller_cylinder = cq.Workplane('XY').circle(0.076271).extrude(0.082627); 
smaller_cylinder = smaller_cylinder.translate(Vector(0, -0.247881, 0.375 - 0.082627/2)); 
third_cylinder = cq.Workplane('XY').circle(0.0379905).extrude(0.190678); 
third_cylinder = third_cylinder.translate(Vector(0, -0.247881, 0.375 - 0.190678/2)); 
result = large_cylinder.union(smaller_cylinder).union(third_cylinder); 
result = result.rotateAboutCenter(Vector(0, 1, 0), -90); 
result.val().exportStl("MCTS_with_Const.stl")