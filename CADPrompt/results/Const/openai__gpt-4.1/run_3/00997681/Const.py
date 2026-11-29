import cadquery as cq

# Dimensions
length = 0.058594
width = 0.75
height = 0.216797

# Step 1: Create a 2D rectangle profile and extrude to solid
solid = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Calculate the fillet radius
fillet_radius = height - 0.1875
if fillet_radius <= 0:
    raise ValueError("Fillet radius must be greater than zero.")

# Step 3: Apply the fillet to the two vertical edges on the 'left' (X = -length/2)
# Select edges parallel to Z at X = -length/2
solid_fillet = (
    solid
    .edges("<X and |Z")
    .fillet(fillet_radius)
)

# Export the solid to STL
solid_fillet.val().exportStl("Const.stl")