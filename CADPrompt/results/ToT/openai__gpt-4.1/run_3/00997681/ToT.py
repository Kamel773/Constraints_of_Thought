import cadquery as cq

# Dimensions
length = 0.058594  # x direction
width = 0.75      # y direction
height = 0.216797  # Extrude in z direction
fillet_radius = height - 0.1875

# Create the base rectangle on the XY plane (centered)
rect = cq.Workplane("XY").rect(length, width)

# Get the four corners (vertices) in y-positive and y-negative order on one long edge
# The rectangle is centered at (0,0),
# Corners are at (±length/2, ±width/2)

# We'll fillet the two corners on the +y (top) edge
# That is, at (±length/2, +width/2)

# Select those two corners
rect = rect.vertices(
    lambda v: abs(v.y - width/2) < 1e-6 and abs(v.x) <= length/2 + 1e-6
).fillet(fillet_radius)

# Extrude to 3D
result = rect.extrude(height)

# Export to STL
result.val().exportStl("ToT.stl")