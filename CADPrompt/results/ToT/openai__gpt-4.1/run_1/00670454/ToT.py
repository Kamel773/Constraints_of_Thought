import cadquery as cq

# Dimensions
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553  # From left edge
inset_y = 0.098684  # From top/bottom edge

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Positions for holes (from left, top/bottom)
hole_x = -length/2 + inset_x  # Left side (assuming center at (0,0))
hole_y_top = width/2 - inset_y
hole_y_bottom = -width/2 + inset_y

# Add two holes
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bottom)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("ToT.stl")