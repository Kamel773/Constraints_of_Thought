import cadquery as cq
# Create the cylinder with specified diameter and height
cylinder = cq.Workplane("XY").circle(1.31858/2).extrude(0.468766)
# Create the rectangular prism (box) with specified dimensions
# The box is created centered at the origin on XY, with its base at Z=0
top_prism = cq.Workplane("XY").box(1.5, 0.1875, 0.075)
# Move the box so its base is flush with the top of the cylinder (centered in XY, on top of the cylinder)
top_prism = top_prism.translate((0, 0, 0.468766 + 0.075/2))
# Combine both solids
result = cylinder.union(top_prism)
result.val().exportStl("MCTS_with_Const.stl")