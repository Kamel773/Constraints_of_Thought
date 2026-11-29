import cadquery as cq

# Parameters
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches
hole_diameter = 0.05  # inches
hole_offset = 0.125  # distance from each edge to hole center (adjustable)
cylinder_outer_dia = 1.0  # inches
cylinder_inner_dia = 0.9375  # inches
cylinder_height = 0.6875  # inches
z_translate = 0.03125  # inches

# 1. Create the square plate
plate = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# 2. Create four corner holes
# Positions: (+/- x, +/- y) near corners
d = square_size / 2 - hole_offset
hole_centers = [
    ( d,  d),
    ( d, -d),
    (-d,  d),
    (-d, -d)
]
plate = (
    plate.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

# 3. Create hollow cylinder (tube)
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_outer_dia/2)
    .circle(cylinder_inner_dia/2)
    .extrude(cylinder_height)
)

# 4. Position the cylinder so it intersects the square in the middle and extends through it
# The bottom of the cylinder should be at -square_thickness/2, so it passes through the plate
# The plate is from Z=0 to Z=square_thickness; center the cylinder at Z=0
cylinder = cylinder.translate((0, 0, square_thickness/2))

# 5. Combine plate and cylinder
assembly = plate.union(cylinder)

# 6. Translate the assembly in Z by 0.03125 inches
assembly = assembly.translate((0, 0, z_translate))

# 7. Export to STL
assembly.val().exportStl("CoT_RS.stl")
