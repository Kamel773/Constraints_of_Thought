import cadquery as cq
# The checker claims the cutout does not go through the cylinder. To ensure a through hole, set the hole depth >= cylinder height.
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.375).faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(0.237219, depth=0.375)
result.val().exportStl("MCTS_with_Const.stl")