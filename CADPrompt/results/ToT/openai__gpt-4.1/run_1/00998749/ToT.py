import cadquery as cq

# Parameters
dx = 0.440093  # width (X)
dy = 0.143395  # height (Y)
dz = 0.143395  # base thickness
wall_height = 0.131228
inner_dx = 0.382387
inner_dy = 0.721321
fillet_radius = 0.017381

# Make base
base = (
    cq.Workplane("XY")
    .rect(dx, dy)
    .extrude(dz)
)

# Walls (as hollow extrusion)
walls = (
    cq.Workplane("XY")
    .workplane(offset=dz)
    .rect(dx, dy)
    .rect(inner_dx, inner_dy)
    .extrude(wall_height, combine=False)
)

# Fillet inner corners at top and bottom of wall
# Select the inner vertical edges
walls = walls.edges(
    cq.selectors.BoxSelector((-inner_dx/2-0.01, -inner_dy/2-0.01, dz),
                             (inner_dx/2+0.01, inner_dy/2+0.01, dz+wall_height))
).fillet(fillet_radius)

# Combine base and walls
box = base.union(walls)

# Final translation
length = dx
width = dy
height = dz + wall_height
box = box.translate((length/2 - 0.030417,
                     width/2 - 0.030417 + 0.001564,
                     height/2))

# Export
box.val().exportStl("ToT.stl")