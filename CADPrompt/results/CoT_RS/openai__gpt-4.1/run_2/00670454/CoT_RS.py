import cadquery as cq

# Dimensions
length = 1.125          # X direction (horizontal)
width = 1.5             # Y direction (vertical)
height = 0.039474       # Z direction (thickness)
hole_dia = 0.059211     # Diameter of holes
inset_x = 0.108553      # Inset from left edge (X)
inset_y = 0.098684      # Inset from top/bottom edge (Y)

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole centers (relative to center of rectangle)
hole_x = -length / 2 + inset_x  # Left side, inset from edge
hole_y_top = width / 2 - inset_y
hole_y_bottom = -width / 2 + inset_y

# Add two holes
result = (
    result
    .faces(">Z").workplane(origin=(0,0,height/2))
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bottom)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
