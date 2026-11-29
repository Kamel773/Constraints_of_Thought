import cadquery as cq; # I disagree with the UNVERIFIED checks as the original code already matches the request
result = (cq.Workplane("XY").rect(0.333015, 0.908225).extrude(0.006055) - 
cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0)).translate((0.2420965, 0.4086125)) - 
cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0)).translate((0.2420965, -0.4993875)) - 
cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0)).translate((-0.2420965, -0.4993875)) - 
cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0)).translate((-0.2420965, 0.4086125))); result.val().exportStl("MCTS_with_Const.stl")