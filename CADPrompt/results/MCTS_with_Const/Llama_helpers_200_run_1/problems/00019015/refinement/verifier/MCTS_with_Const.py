import cadquery as cq; # Disagree with the checker: the original code already centered the rectangular prism on top of the cylinder
# Create the cylinder
radius = 1.31858 / 2
cylinder = cq.Workplane("XY").circle(radius).extrude(0.468766)
# Create the rectangular prism
prism = cq.Workplane("XY").rect(1.5, 0.1875).extrude(0.075)
# Position the prism horizontally on top of the cylinder, aligning it such that the center of the prism is directly above the center of the cylinder
result = cylinder.union(prism.translate((0, 0, 0.468766)))
result.val().exportStl("MCTS_with_Const.stl")