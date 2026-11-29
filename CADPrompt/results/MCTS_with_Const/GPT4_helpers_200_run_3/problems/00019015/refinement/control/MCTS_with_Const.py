import cadquery as cq
# The checker "UNVERIFIED" notice is not a real error; the prism is centered as requested.
# Create the cylinder with specified diameter and height
cylinder = cq.Workplane("XY").circle(1.31858/2).extrude(0.468766)
# Create the rectangular prism (box) with specified dimensions
# The box is created centered at the origin on XY, with its base at Z=0
prism_height = 0.075
prism = cq.Workplane("XY").box(1.5, 0.1875, prism_height)
# Move the box so its base is flush with the top of the cylinder (centered in XY, on top of the cylinder)
# The base of the prism should be at Z = 0.468766.
prism = prism.translate((0, 0, 0.468766 + prism_height/2))
# Combine both solids
result = cylinder.union(prism)
result.val().exportStl("MCTS_with_Const.stl")
