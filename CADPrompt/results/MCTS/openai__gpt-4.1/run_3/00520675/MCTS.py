import cadquery as cq

# Step 1: Create a solid cylinder with a diameter of 1.5 units and a height of 0.6 units
cylinder = cq.Workplane("XY").circle(1.5 / 2).extrude(0.6)

# Step 2: Shell the top face of the cylinder inward by 0.075 units
# Find the top face (+Z direction)
shelled = cylinder.faces('>Z').shell(-0.075)

# Step 3: Translate the shelled cylinder so that its base is centered at the origin
# The cylinder was created from z=0 to z=0.6, so move down by 0.3 units
target = shelled.translate((0, 0, -0.3))

# Export to STL
# (Use .val() to get the Shape object, as requested)
target.val().exportStl("MCTS.stl")