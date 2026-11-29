from cadquery import cq

# Define the dimensions
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = 0.01  # Small fillet radius to avoid errors

# Sketch a rectangle
rect = cq.Workplane("XY").rect(length, width)

# Extrude the rectangle to create a 3D object before applying fillet
extruded_rect = rect.extrude(height)

# Modify two corners on one of the longer edges of the rectangle by adding rounded corners
filleted_rect = extruded_rect.faces("<Z").fillet(fillet_radius)

# Save the result as an STL file
filleted_rect.val().exportStl("MCTS.stl")