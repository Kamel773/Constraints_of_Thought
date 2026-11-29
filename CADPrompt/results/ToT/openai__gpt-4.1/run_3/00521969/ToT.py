import cadquery as cq

# Parameters
top_length = 0.74999
side_width = 0.73843
height = 0.11078
fillet_radius = 0.038
corner_radius = min(top_length, side_width) * 0.15  # Reasonable corner radius

# Create the rounded square (rectangle with filleted corners)
result = (
    cq.Workplane("XY")
    .rect(top_length, side_width, forConstruction=False)
    .vertices()
    .fillet(corner_radius)
    .extrude(height)
    .edges("|Z")
    .fillet(fillet_radius)
)

# Export to STL
result.val().exportStl("ToT.stl")