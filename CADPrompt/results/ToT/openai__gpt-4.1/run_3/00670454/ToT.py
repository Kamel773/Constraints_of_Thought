import cadquery as cq

# Dimensions
dx = 1.125      # length (X)
dy = 1.5        # width (Y)
dz = 0.039474   # height (Z)
hole_dia = 0.059211
inset_x = 0.108553
inset_y = 0.098684

# Start the base
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Calculate hole centers (left side, top and bottom)
hole_x = -dx/2 + inset_x
hole_y_top = dy/2 - inset_y
hole_y_bot = -dy/2 + inset_y

# Add two holes
result = (
    result
    .faces("<Z")  # bottom face
    .workplane()
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bot)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("ToT.stl")