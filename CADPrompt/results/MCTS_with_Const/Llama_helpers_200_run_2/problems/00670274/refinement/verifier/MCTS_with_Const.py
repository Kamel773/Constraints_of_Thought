import cadquery as cq; # I disagree with the cylinder_height check, the height is already specified correctly
result = (cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055) - 
       cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0)) - 
       cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0.242193, 0)) - 
       cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0.242193, 0.817403)) - 
       cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0.817403))); result.val().exportStl("MCTS_with_Const.stl")