import cadquery as cq

# Parameters
dx = 0.668421  # length (X)
dy = 0.334211  # width (Y)
dz = 0.668421  # height
cutout_diameter = 0.2625
cutout_radius = cutout_diameter / 2

# Create main square block (2D)
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Position of the top-right corner (assuming center at (0,0))
x_corner = dx / 2

# The 'top-right' in CADQuery's XY plane is (+x, +y)
y_corner = dy / 2

# Create the circular cutout as a solid cylinder at the corner
cutout = (
    cq.Workplane("XY")
    .center(x_corner, y_corner)
    .circle(cutout_radius)
    .extrude(dz + 1e-3)  # Slightly overshoot to guarantee cut
)

# Subtract the cutout from the block
result = result.cut(cutout)

# Export to STL
result.val().exportStl("ToT.stl")