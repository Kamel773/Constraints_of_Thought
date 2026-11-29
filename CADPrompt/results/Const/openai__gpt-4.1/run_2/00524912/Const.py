import cadquery as cq

# Door dimensions
DOOR_LENGTH = 0.416808  # X
DOOR_WIDTH = 0.033235   # Y
DOOR_HEIGHT = 0.75      # Z

# Hinge dimensions
HINGE_LENGTH = 0.211685  # Along X before rotation
HINGE_WIDTH = 0.065736   # Along Y before rotation
HINGE_HEIGHT = 0.411987  # Extrude

# Padding from the base of the door for the hinge in Z
HINGE_Z_PADDING = 0.0065309

# Step 1-2: Create the door, centered at origin in the XY plane
# Door rectangle in XY, extruded along Z

door = (
    cq.Workplane("XY")
    .rect(DOOR_LENGTH, DOOR_WIDTH)
    .extrude(DOOR_HEIGHT)
)

# Step 3-5: Create the hinge, centered at origin, in the YZ plane
# To get a rectangle in YZ plane, draw in XY and rotate 90 deg about Z
hinge = (
    cq.Workplane("XY")
    .rect(HINGE_LENGTH, HINGE_WIDTH)
    .extrude(HINGE_HEIGHT)
    .rotate((0,0,0), (0,0,1), 90)  # rotate 90 deg about Z-axis
)

# Step 6: Translate hinge so that its min_x coincides with door's min_x, and min_z = min_z(door) + padding
# First, both door and hinge are centered at (0,0,0)
# min_x(door) = -DOOR_LENGTH/2
# min_x(hinge) after rotation: originally, min_x(hinge) = -HINGE_LENGTH/2 along X, but after rotation, the X and Y axes swap
# After 90 deg rotation around Z, hinge's rectangle has its long dimension along Y.
# The new X coordinates: X' = -HINGE_WIDTH/2 to +HINGE_WIDTH/2
# So min_x(hinge) after rotation = -HINGE_WIDTH/2
# We want min_x(hinge) == min_x(door) => translation in X by (-DOOR_LENGTH/2) - (-HINGE_WIDTH/2) = (-DOOR_LENGTH + HINGE_WIDTH)/2

# For Z: door is extruded from Z=0 to Z=DOOR_HEIGHT, so min_z(door) = 0
# Hinge is also extruded from Z=0 to HINGE_HEIGHT (since we started at Z=0), so min_z(hinge) = 0
# We want min_z(hinge) = min_z(door) + padding = 0 + HINGE_Z_PADDING => translate hinge in Z by HINGE_Z_PADDING

hinge = (
    hinge.translate( (
        (-DOOR_LENGTH + HINGE_WIDTH)/2,  # X translation
        0,                              # Y translation (centered)
        HINGE_Z_PADDING                 # Z translation
    ))
)

# Step 7: Ensure hinge dimensions are about half those of the door (already satisfied by input values)

# Union hinge and door solids
assembly = door.union(hinge)

# Export
assembly.val().exportStl("Const.stl")