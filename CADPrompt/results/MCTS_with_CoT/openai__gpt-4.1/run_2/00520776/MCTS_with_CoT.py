import cadquery as cq
# Step 1: Draw the outer circle (base profile) on the XY plane at the origin
result = cq.Workplane('XY').circle(1.5 / 2)
# Step 2: Extrude the circle upward to form the cylinder
result = result.extrude(0.381001)
# Step 3: Draw the inner circle (hole profile) at the center of the top face
result = result.faces('>Z').workplane().circle(0.060198 / 2)
# Cut the hole by extruding negatively through the entire height
result = result.cutThruAll()
# Export the solid
result.val().exportStl("MCTS_with_CoT.stl")