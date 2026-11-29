import cadquery as cq
# Step 1: Create the cylinder base
cylinder_height = 0.468766
diameter = 1.31858
cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(cylinder_height)
# Step 2: Create the rectangular prism
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height)
# Step 3: Position the prism on top of the cylinder, centered
prism = prism.translate((0, 0, cylinder_height + prism_height / 2))
# Combine the two solids
result = cylinder.union(prism)
result.val().exportStl("MCTS_with_CoT.stl")