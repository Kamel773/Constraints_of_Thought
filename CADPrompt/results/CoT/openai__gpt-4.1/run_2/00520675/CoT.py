import cadquery as cq

# Step 1: Create a cylinder with diameter 1.5 and height 0.6 (centered along Z)
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.6)

# Step 2: Shell the top face inward by 0.075 units
# First, select the top face (largest Z)
shelled = cyl.faces("+Z").shell(-0.075)

# Step 3: Move the cylinder so its base is at Z=0 and centered on XY
# After extrusion, base is at Z=0, so we only need to center on XY (already is)
# But if the cylinder was not centered, we could use .translate()
# For demonstration, ensure base is at (0,0,0):
shelled = shelled.translate((0,0,-shelled.val().BoundingBox().zmin))

# Export to STL
shelled.val().exportStl("CoT.stl")