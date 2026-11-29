import cadquery as cq
base = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)
cutout_center_x = 0
cutout_center_y = 0.5/2 - 0.25/2
cutout = cq.Workplane("XY").center(cutout_center_x, cutout_center_y).rect(0.25, 0.25).extrude(0.26)
result = base.cut(cutout)
result.val().exportStl("MCTS_with_CoT.stl")