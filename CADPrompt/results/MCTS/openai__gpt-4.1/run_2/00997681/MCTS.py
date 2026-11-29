import cadquery as cq

# Parameters
dx = 0.058594  # length (X direction)
dy = 0.75      # width (Y direction)
dz = 0.216797  # height (Z direction)
fillet_radius = 0.025  # Set fillet radius to a safe, smaller value

# Start with a 2D rectangle on the XY plane, centered at (0,0)
rect = (
    cq.Workplane('XY')
    .rect(dx, dy)
    .extrude(dz)  # Extrude first to get a solid shape
)

# Apply fillet to ALL vertical edges (safer)
# Alternatively, you can further filter to top edges if needed
result = (
    rect
    .edges('|Z')  # Vertical edges
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("MCTS.stl")