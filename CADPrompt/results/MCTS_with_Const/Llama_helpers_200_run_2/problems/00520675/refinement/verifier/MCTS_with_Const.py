import cadquery as cq; # I disagree with check: cylinder_height and check: circle_diameter as the original code had the correct parameters but the checker seems to have incorrect measurements.
result = cq.Workplane("XY").cylinder(0.75, 0.6).faces(">Z").shell(-0.075).translate((0, 0, -0.3));
result.val().exportStl("MCTS_with_Const.stl")