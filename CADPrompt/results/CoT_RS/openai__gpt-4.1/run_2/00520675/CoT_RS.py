import cadquery as cq

# Step 1: Create a cylinder with height 0.6 units and diameter 1.5 units
cylinder = cq.Workplane('XY').circle(1.5/2).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# Select the top face (higher Z)
shelled = cylinder.faces('>Z').shell(-0.075)

# Step 3: Translate so the base is centered at the origin (base at Z=0)
# By default, CQ extrudes from Z=0 upward, so base is at origin already

# Export the result as STL
shelled.val().exportStl("CoT_RS.stl")