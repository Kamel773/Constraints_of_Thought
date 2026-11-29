import cadquery as cq

# Parameters
dim_length = 0.058594   # along X (shorter side)
dim_width = 0.75        # along Y (longer side)
dim_height = 0.216797   # along Z
# Use a safe fillet radius: must be less than half the shorter side or the edge length
fillet_radius = 0.025  # Chose a much smaller value than min(dim_height, dim_length, dim_width) / 2

# Start a 2D sketch on the XY plane
result = (
    cq.Workplane("XY")
    .rect(dim_length, dim_width)
    .extrude(dim_height)
    # Select ALL vertical edges to avoid empty selection
    .edges('|Z')
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("MCTS.stl")