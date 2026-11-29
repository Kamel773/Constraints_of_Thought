from cadquery import cq

# Define the dimensions of the rectangle
length = 0.058594
width = 0.75
height = 0.216797

# Calculate the fillet radius
top_fillet_radius = 0.01
bottom_fillet_radius = 0.01

# Create a 2D rectangle
rect = cq.Workplane('XY').rect(length, width)

# Fillet two corners on one of the longer edges
filleted_rect = (rect.fillet(top_fillet_radius).vertices("<X<0 AND <Y<0").fillet(bottom_fillet_radius).vertices("<X>0 AND <Y<0")).fillet(bottom_fillet_radius)

# Extrude the modified 2D shape to create the 3D object
result = filleted_rect.extrude(height)

# Save the result as an STL file
result.val().exportStl("CoT.stl")