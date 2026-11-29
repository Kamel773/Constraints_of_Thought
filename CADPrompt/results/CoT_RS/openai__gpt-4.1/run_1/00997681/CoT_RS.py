import cadquery as cq

# Parameters
dx = 0.058594  # length (along X)
dy = 0.75      # width  (along Y)
dz = 0.216797  # height (extrude)
fillet_radius = dz - 0.1875

# Create base rectangle on the XY plane
rect = cq.Workplane('XY').rect(dx, dy)

# Extrude the rectangle first to create a solid
solid = rect.extrude(dz)

# Fillet the two rightmost edges (edges at Xmax) instead of vertices
result = solid.edges('>X').fillet(fillet_radius)

# Export as STL
result.val().exportStl("CoT_RS.stl")
