import cadquery as cq

# Dimensions
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875  # Calculate fillet radius

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)              # First create the solid
    .edges()                     # Select all edges for filleting
    .fillet(fillet_radius)        # Apply fillet
)

# Export to STL
result.val().exportStl("CoT.stl")
