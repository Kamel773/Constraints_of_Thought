import cadquery as cq

# Dimensions
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553  # inset from the left edge
inset_y = 0.098684  # inset from the top/bottom edge

# Base rectangle
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions (on left side, top and bottom)
hole_x = -length/2 + inset_x  # Left side
hole_y_top = width/2 - inset_y
hole_y_bot = -width/2 + inset_y

# Add holes
result = (
    result
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bot)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT.stl")