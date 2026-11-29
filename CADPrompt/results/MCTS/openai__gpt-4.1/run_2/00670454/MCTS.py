import cadquery as cq

# Dimensions
length = 1.125        # X-direction (horizontal)
width = 1.5           # Y-direction (vertical)
height = 0.039474     # Thickness of the plate
hole_dia = 0.059211
inset_x = 0.108553    # Distance from left edge (X)
inset_y = 0.098684    # Distance from top/bottom edge (Y)

# Start with the base rectangle on the XY plane
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate positions for the two holes (from the left edge, and from top/bottom edge)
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
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")