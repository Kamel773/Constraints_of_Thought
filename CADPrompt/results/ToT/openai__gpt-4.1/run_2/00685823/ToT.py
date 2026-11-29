import cadquery as cq

# Parameters
dx = 0.668421  # length (x direction)
dy = 0.334211  # width (y direction)
dz = 0.668421  # height
cutout_diam = 0.2625  # circle cutout diameter
cutout_rad = cutout_diam / 2

# Calculate the center of the circle at the top-right corner
# The corner is at (dx/2, dy/2)
circle_center = (dx/2, dy/2)

# Start with a square block
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Create the circular cutout at the top-right corner
# Project circle on top face and cut down
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(circle_center[0] - dx/2, circle_center[1] - dy/2)
    .circle(cutout_rad)
    .cutBlind(-dz)
)

# Export to STL
result.val().exportStl("ToT.stl")