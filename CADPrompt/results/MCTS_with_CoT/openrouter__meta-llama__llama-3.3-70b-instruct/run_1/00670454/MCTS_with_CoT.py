import cadquery as cq
result = (cq.Workplane("XY").rect(1.125, 1.5).extrude(0.039474) - 
       cq.Workplane("XY").move(0.108553, 0.098684).circle(0.059211 / 2).extrude(0.039474).translate((0, 1.5 - 2 * 0.098684, 0)) - 
       cq.Workplane("XY").move(0.108553, 0.098684).circle(0.059211 / 2).extrude(0.039474).translate((0, 0, 0)))
result.val().exportStl("MCTS_with_CoT.stl")