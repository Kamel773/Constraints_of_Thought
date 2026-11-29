import cadquery as cq

# Dimensions
dx = 0.058594  # length (X)
dy = 0.75     # width  (Y)
dz = 0.216797 # height (Z)
fillet_radius = dz - 0.1875

# Create base rectangle and extrude to 3D
result = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Select the two corners on one long edge (Y = +dy/2)
corners = [
    (dx/2, dy/2, dz),
    (-dx/2, dy/2, dz),
]

# Fillet only the two top vertices at Y=+dy/2 (and Z=dz)
for corner in corners:
    result = result.vertices(
        lambda v: abs(v.X - corner[0]) < 1e-6 and abs(v.Y - corner[1]) < 1e-6 and abs(v.Z - corner[2]) < 1e-6
    ).fillet(fillet_radius)

# Export as STL
result.val().exportStl("ToT.stl")