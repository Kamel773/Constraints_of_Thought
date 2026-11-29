import cadquery as cq

# Dimensions
length = 0.058594      # Along X
width = 0.75          # Along Y
height = 0.216797     # Extrusion height (Z)
fillet_radius = height - 0.1875

# Create the base rectangle and immediately extrude
rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Fillet requires edges to be selected, not vertices.
# Select the edges at the top face with Y == +width/2 (i.e. far edge in the Y+ direction)
# This selector will get those top outer edges:
result = (
    rect
    .edges("<Y and >Z")
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
