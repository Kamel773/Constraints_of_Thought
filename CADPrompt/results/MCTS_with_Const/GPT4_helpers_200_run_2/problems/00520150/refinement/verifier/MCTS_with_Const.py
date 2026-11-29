import cadquery as cq

length = 0.75
width = 0.75
height = 0.1875
arm_thickness = 0.25

horizontal = cq.Workplane("XY").rect(length, arm_thickness).extrude(height)
vertical = cq.Workplane("XY").rect(arm_thickness, width).extrude(height)
result = horizontal.union(vertical)
result.val().exportStl("MCTS_with_Const.stl")