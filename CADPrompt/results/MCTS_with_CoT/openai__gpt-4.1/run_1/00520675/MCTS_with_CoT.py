import cadquery as cq
# Step 1: Create a cylinder with a diameter of 1.5 units and a height of 0.6 units
cyl = cq.Workplane('XY').circle(1.5/2).extrude(0.6)
# Step 2: Shell the top face inward by 0.075 units
# The top face is the one with the highest Z
cyl_shelled = cyl.faces('>Z').shell(-0.075)
# Step 3: Translate so the base is centered at the origin
# After extrusion, the base is at Z=0 and top at Z=0.6. To center the base at the origin, move down by 0.0 in X/Y and 0.0 in Z (already at origin), but if the 'centered' base means Z=0 at origin, it's already correct. But if the base is at Z=0 and we want that face centered at Z=0, nothing needed. To be explicit, let's move the object so its base is at Z=0 and the center is at (0, 0, 0)
result = cyl_shelled.translate((0, 0, -cyl_shelled.val().BoundingBox().zmin))
result.val().exportStl("MCTS_with_CoT.stl")