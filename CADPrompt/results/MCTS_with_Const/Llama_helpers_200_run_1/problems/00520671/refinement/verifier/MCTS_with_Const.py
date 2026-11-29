import cadquery as cq
# Disagree with: cylinder_height check, the height of the second cylinder in the original code was incorrect
result = (cq.Workplane("XY").circle(0.75).extrude(0.375))
first_cylinder = (cq.Workplane("XY").circle(0.75).extrude(0.06))
result = first_cylinder.union(result)
cutter = cq.Workplane("XY").rect(0.21, 0.45).center(0.75 - 0.075, 0).extrude(0.06)
result = result.cut(cutter)
result.val().exportStl("MCTS_with_Const.stl")