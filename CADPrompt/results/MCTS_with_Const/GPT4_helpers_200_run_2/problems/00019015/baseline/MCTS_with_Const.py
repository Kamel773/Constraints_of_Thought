import cadquery as cq
# Create the cylinder with specified diameter and height
cylinder = cq.Workplane("XY").circle(1.31858 / 2).extrude(0.468766)
# Create the rectangular prism with the given dimensions
prism = cq.Workplane("XY").box(1.5, 0.1875, 0.075)
# Calculate Z position: base of prism sits flush atop cylinder
prism_z = 0.468766 + 0.075 / 2
# Move prism to correct position and combine
model = cylinder.union(prism.translate((0, 0, prism_z)))
result = model
result.val().exportStl("MCTS_with_Const.stl")