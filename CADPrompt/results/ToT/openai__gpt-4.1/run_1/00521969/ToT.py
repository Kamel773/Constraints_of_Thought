import cadquery as cq

# Parameters
top_length = 0.74999
side_width = 0.73843
height = 0.11078
fillet_radius = 0.038
corner_radius = fillet_radius  # Use same as fillet for smoothness

# Create a 3D solid with rounded rectangle profile and filleted top edges
result = (
    cq.Workplane("XY")
    .rect(top_length, side_width, radius=corner_radius)
    .extrude(height)
    .edges("|Z and >Z")
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("ToT.stl")