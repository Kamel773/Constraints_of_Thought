import cadquery as cq

# Step 1: Define dimensions
length = 0.058594   # Along X (short edge)
width = 0.75       # Along Y (long edge)
height = 0.216797  # Extrusion height

# Step 2: Calculate fillet radius
fillet_radius = height - 0.1875

# Step 3: Create base rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 4: Fillet two corners on one long edge (+Y edge)
# Vertices at (length/2, width/2) and (-length/2, width/2)
# Use vertex selection with coordinate filtering
filleted = (
    base.vertices(
        "<Y".format(width/2)  # Correction: use string syntax selector, or better, use a lambda
    ).fillet(fillet_radius)
)

# The above is still not correct. The issue is that cadquery's string selector does not accept 'Y == value' format.
# Instead, use a lambda selector:
filleted = (
    base.vertices(lambda v: abs(v.Y - width/2) < 1e-6)
    .fillet(fillet_radius)
)

# Step 5: Export as STL
filleted.val().exportStl("Const.stl")