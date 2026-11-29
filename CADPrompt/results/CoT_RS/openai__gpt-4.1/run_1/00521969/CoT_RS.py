import cadquery as cq

# Parameters
total_length = 0.74999  # X direction
width = 0.73843        # Y direction
extrude_height = 0.11078
fillet_radius = 0.038
corner_radius = 0.038

# Create the rounded square base as a rectangle with filleted corners
rounded_square = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(extrude_height)
    .edges('|Z').fillet(corner_radius)
    .edges().fillet(fillet_radius)
)

# Export as STL
rounded_square.val().exportStl("CoT_RS.stl")