import cadquery as cq

# Step 1: Define main dimensions
length = 0.058594      # Along X
width = 0.75          # Along Y
height = 0.216797     # Extrude height (Z)

# Step 2: Calculate fillet radius
fillet_radius = height - 0.1875

# Step 3: Create 2D rectangle on XY plane, center at (0,0)
rect = cq.Workplane("XY").rect(length, width)

# Step 4: Fillet two corners on one of the longer edges
# The correct selector uses only one '=' (not '==') in CadQuery for string selectors
wp_fillet = rect.vertices(f'<X = {(-length/2):.6f}>').fillet(fillet_radius)

# Step 5: Extrude to 3D
solid = wp_fillet.extrude(height)

# Step 6: Export as STL
solid.val().exportStl("CoT.stl")
