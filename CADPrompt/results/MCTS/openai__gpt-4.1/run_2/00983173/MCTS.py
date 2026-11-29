import cadquery as cq

# Dimensions
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches
hole_dia = 0.05  # inches
hole_offset = 0.125  # distance from edge to hole center
cyl_outer_dia = 1.0  # inches
cyl_inner_dia = 0.9375  # inches
cyl_height = 0.6875  # inches
z_translate = 0.03125  # inches

# 1. Create the square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# 2. Drill four tiny holes near the corners
hole_positions = [
    ( (square_size/2 - hole_offset),  (square_size/2 - hole_offset)),
    (-(square_size/2 - hole_offset),  (square_size/2 - hole_offset)),
    (-(square_size/2 - hole_offset), -(square_size/2 - hole_offset)),
    ( (square_size/2 - hole_offset), -(square_size/2 - hole_offset)),
]
base = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints(hole_positions)
    .hole(hole_dia)
)

# 3. Create hollow cylinder, centered on the square
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia/2)
    .circle(cyl_inner_dia/2)
    .extrude(cyl_height)
)

# 4. Combine: union the cylinder to the base, with the cylinder extending through the base
# The base is at z=0..square_thickness, cylinder at z=0..cyl_height, so align their bases at z=0
assembly = base.union(cylinder)

# 5. Translate the entire assembly slightly in Z
assembly = assembly.translate((0, 0, z_translate))

# 6. Export
assembly.val().exportStl("MCTS.stl")