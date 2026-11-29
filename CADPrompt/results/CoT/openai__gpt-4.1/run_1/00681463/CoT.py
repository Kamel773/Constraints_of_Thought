import cadquery as cq

# Parameters
dx = 1.5            # length
wy = 0.004152       # width
hz = 0.720946       # height
fillet_radius = 0.004152 / 2 - 1e-6  # Slightly less than half width to avoid overfillet

# Create base box
result = (
    cq.Workplane("XY")
    .box(dx, wy, hz)
)

# Ensure fillet radius does not exceed half the smallest box dimension
max_fillet_radius = min(dx, wy, hz) / 2 - 1e-6
safe_fillet_radius = min(fillet_radius, max_fillet_radius)

# Fillet lengthwise edges (along X axis)
result = result.edges('|X').fillet(safe_fillet_radius)

# Export to STL
result.val().exportStl("CoT.stl")
