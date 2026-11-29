import cadquery as cq

# Parameters
top_length = 0.74999
side_width = 0.73843
extrude_height = 0.11078
fillet_radius = 0.038
corner_radius = fillet_radius  # Use same radius for consistent rounding

# Create a rounded rectangle on the XY plane, extrude, then fillet vertical edges
rounded_square = (
    cq.Workplane("XY")
    .rect(top_length, side_width, forConstruction=False)
    .extrude(extrude_height)
    .edges('|Z')
    .fillet(fillet_radius)
)

# Export the result to STL
rounded_square.val().exportStl("CoT_RS.stl")
