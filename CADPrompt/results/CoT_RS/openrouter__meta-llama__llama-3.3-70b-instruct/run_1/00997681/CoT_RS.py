from cadquery import cq

# Define the dimensions of the rectangle
length = 0.058594
width = 0.75
height = 0.216797

# Calculate the fillet radius
t = 0.1875 # Thickness of the object
fillet_radius = min(0.1, (height - t) / 2)

# Create a 2D rectangle
rect = cq.Workplane("XY").rect(length, width)

# Extrude the 2D shape to create the 3D object
extruded_rect = rect.extrude(height)

# Add fillets to two corners on one of the longer edges
filleted_rect = extruded_rect.faces(">Z").fillet(fillet_radius)

# Save the result as an STL file
filleted_rect.val().exportStl("CoT_RS.stl")