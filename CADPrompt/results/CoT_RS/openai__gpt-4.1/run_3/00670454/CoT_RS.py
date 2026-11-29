import cadquery as cq

# Dimensions
length = 1.125        # X dimension
width = 1.5           # Y dimension
height = 0.039474     # Z dimension
hole_diam = 0.059211
inset_x = 0.108553    # from left edge
inset_y = 0.098684    # from top/bottom edge

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole centers (relative to center)
hole_x = -length/2 + inset_x
hole_y_top = width/2 - inset_y
hole_y_bottom = -width/2 + inset_y

# Add the two holes
result = (
    result
    .faces("+Z")
    .workplane()
    .pushPoints([
        (hole_x, hole_y_top),
        (hole_x, hole_y_bottom)
    ])
    .hole(hole_diam)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")