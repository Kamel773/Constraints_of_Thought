import cadquery as cq

# Step 1: Create a cylinder with a height of 0.6 units and a diameter of 1.5 units.
cylinder = cq.Workplane("XY").circle(1.5/2).extrude(0.6)

# Step 2: Shell the top face of the cylinder inward by 0.075 units.
# Find the top face (highest Z)
maxZ = cylinder.faces("<Z").val().BoundingBox().zmax
shelled = cylinder.faces("<Z").shell(-0.075)

# Step 3: Translate so that the base is centered at the origin (base at Z=0).
# By default, cylinder base is at Z=0, so no translation is necessary.
# However, ensure the base is at Z=0 (in case shell changes origin), so reposition if needed.
# We'll move the lowest Z to Z=0.
zmin = shelled.val().BoundingBox().zmin
final = shelled.translate((0, 0, -zmin))

# Export the result
final.val().exportStl("MCTS.stl")