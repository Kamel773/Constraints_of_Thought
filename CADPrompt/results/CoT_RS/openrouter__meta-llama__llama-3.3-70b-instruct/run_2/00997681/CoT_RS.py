from cadquery import cq

# Define the dimensions
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = 0.029297  # Ensure the fillet radius is reasonable

# Create a rectangle and extrude it to 3D
rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Fillet two corners on one of the longer edges
temporary_rect = rect.fillet(fillet_radius)
filleted_rect = temporary_rect.vertices("<Z and >Y and <X").fillet(fillet_radius)

# Save the output as an STL file
filleted_rect.val().exportStl("CoT_RS.stl")