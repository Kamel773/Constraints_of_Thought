import cadquery as cq

# Step 1: Create a rectangular solid with specified dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0018  # Smallest side divided by 2 is maximum safe radius

# Create the base box at origin
solid = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Step 2: Apply a fillet to all edges along the length (X) direction
# These are the edges parallel to the X axis
# Fillet radius must be strictly less than half the smallest box dimension (width)
# Otherwise the fillet operation will fail.
solid = solid.edges('|X').fillet(fillet_radius)

# Export the resulting object
solid.val().exportStl("Const.stl")