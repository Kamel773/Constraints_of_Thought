import cadquery as cq

# Dimensions
length = 1.125
width = 1.5
height = 0.039474
hole_diameter = 0.059211
inset_length = 0.108553
inset_width = 0.098684

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole centers (on the left side, at top and bottom)
hole_x = -length/2 + inset_length
hole_y_top = width/2 - inset_width
hole_y_bottom = -width/2 + inset_width

# Add two holes
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bottom)])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")