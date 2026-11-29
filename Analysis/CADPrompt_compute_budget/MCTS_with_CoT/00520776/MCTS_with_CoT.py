import cadquery as cq

# Step 1: Draw the base circle for the outer cylinder
result = cq.Workplane('XY').circle(1.5 / 2)

# Step 2: Extrude the circle to form the cylinder
result = result.extrude(0.381001)

# Step 3: Draw the smaller circle at the center of the top face for the hole and cut through
result = result.faces('>Z').workplane().circle(0.060198 / 2).cutThruAll()

# Export the solid to STL
result.val().exportStl("MCTS_with_CoT.stl")