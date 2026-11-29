import cadquery as cq

# Dimensions
length = 1.125      # X direction
width = 1.5         # Y direction
height = 0.039474   # Z direction
hole_dia = 0.059211
inset_x = 0.108553   # inset from left edge (X)
inset_y = 0.098684   # inset from top/bottom (Y)

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions (relative to center)
hole_x = -length/2 + inset_x  # left side
hole_y_top = width/2 - inset_y
hole_y_bottom = -width/2 + inset_y

# Add the two holes
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([
        (hole_x, hole_y_top),
        (hole_x, hole_y_bottom)
    ])
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT.stl")