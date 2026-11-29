import cadquery as cq

# Parameters
dx = 1.5        # length
dy = 0.004152   # width
dz = 0.720946   # height
fillet_radius = 0.077855

# Create the base box
result = (
    cq.Workplane('XY')
    .box(dx, dy, dz)
)

# The fillet radius must be less than half the minimum of dy or dz
# Here, dy << fillet_radius, so cap the radius accordingly
effective_radius = min(fillet_radius, dy/2 - 1e-6, dz/2 - 1e-6)
if effective_radius <= 0:
    print(f"Warning: fillet_radius {fillet_radius} is too large for the box width ({dy}). No fillet will be applied.")
else:
    if effective_radius < fillet_radius:
        print(f"Warning: fillet_radius {fillet_radius} is too large for the box width ({dy}). Using {effective_radius} instead.")
    result = result.edges('|X').fillet(effective_radius)

# Export to STL
result.val().exportStl('CoT_RS.stl')
