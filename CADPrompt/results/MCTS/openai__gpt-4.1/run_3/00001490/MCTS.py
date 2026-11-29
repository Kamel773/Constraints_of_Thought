import cadquery as cq

# Step 1: Create a solid cylinder with a radius of 0.75 units and a height of 0.48649 units
cylinder = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Step 2: Cut a central hole with a diameter of 0.243243243243244 units through the entire height
# The hole is aligned along the Z axis (center of the cylinder)
hole_radius = 0.243243243243244 / 2.0
cylinder = cylinder.faces('>Z').workplane(centerOption='CenterOfMass').hole(0.243243243243244, 0.48649)

# Step 4: Position the finished part at the origin (already at origin by default in CadQuery)
# Step 3: The hole is properly aligned by construction

# Export the result as STL
cylinder.val().exportStl("MCTS.stl")