import cadquery as cq

# Step 1: Create a cylinder with a diameter of 1.5 units and a height of 0.6 units
cyl = cq.Workplane('XY').circle(1.5/2).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# Identify the top face (highest Z)
cyl_shelled = cyl.faces('>Z').shell(-0.075)

# Step 3: Translate so the base is centered at the origin
# The base is at z=0, so translate down by 0.6/2 to center base at origin
result = cyl_shelled.translate((0, 0, 0.6/2))

result.val().exportStl("MCTS_with_CoT.stl")