import cadquery as cq

# Step 1 & 2: Define the larger rectangle (door) in the X-Y plane, centered at the origin
rect1_length = 0.416808
rect1_width = 0.033235
rect1_height = 0.75

# Create the door (rect1) in the XY plane, centered at origin
rect1 = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rect1_length, rect1_width, centered=True)
    .extrude(rect1_height)
)

# Step 3: Define the smaller rectangle (hinge) dimensions
rect2_length = 0.211685  # along Y in YZ plane
rect2_width = 0.065736   # along Z in YZ plane
rect2_height = 0.411987  # extrusion along X in YZ plane

# Step 4: Create the hinge (rect2) in the YZ plane, centered at origin, extrude along X
rect2 = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(rect2_length, rect2_width, centered=True)
    .extrude(rect2_height, both=False)
)

# Step 5: Center rect2 at the same point as rect1 (already at origin)

# Step 6: Translate rect2 so that its minX coincides with rect1's maxX, and its base is slightly above rect1's base by the given padding
# rect2 extrudes along X, so its center is at (rect2_height/2, 0, 0) in its own coordinates
# rect2 minX = -(rect2_height/2), maxX = +(rect2_height/2)
# rect1 maxX = +(rect1_length/2)
# We want rect2's minX coincident with rect1's maxX, so shift rect2 along X by:
# translation_x = rect1_length/2 + rect2_height/2

# For base padding:
# rect1 base Z = 0
# rect2 center Z = 0
# rect2's bottom face = -rect2_width/2
# We want rect2's bottom face at base_padding above rect1's base
base_padding = 0.0065309
translation_x = rect1_length/2 + rect2_height/2
translation_z = base_padding + rect2_width/2

rect2 = rect2.translate((translation_x, 0, translation_z))

# Step 7: (Constraint checks handled by dimension assignment above)

# Combine the two solids
assembly = rect1.union(rect2)

# Export
assembly.val().exportStl("Const.stl")