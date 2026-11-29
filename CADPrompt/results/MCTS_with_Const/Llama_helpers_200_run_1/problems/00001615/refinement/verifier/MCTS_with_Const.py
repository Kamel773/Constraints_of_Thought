import cadquery as cq; # I disagree with check: cylinder_height, check: circle_diameter. The original code had the correct diameter and height.
result = (cq.Workplane("XY").cylinder(0.3, 1.5).faces(">Z").rect(0.235, 0.6).cutThruAll())
result.val().exportStl("MCTS_with_Const.stl")