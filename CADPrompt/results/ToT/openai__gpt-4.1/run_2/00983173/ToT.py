import cadquery as cq

# Dimensions (in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_radius = hole_diameter / 2
hole_offset = 0.125  # Distance from each edge to hole center

cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875

z_translate = 0.03125

# 1. Create square base
square = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# 2. Add four corner holes
hole_positions = [
    ( square_size/2 - hole_offset,  square_size/2 - hole_offset),
    (-square_size/2 + hole_offset,  square_size/2 - hole_offset),
    (-square_size/2 + hole_offset, -square_size/2 + hole_offset),
    ( square_size/2 - hole_offset, -square_size/2 + hole_offset),
]

for x, y in hole_positions:
    square = (
        square.faces('>Z')
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# 3. Create hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia/2)
    .circle(cyl_inner_dia/2)
    .extrude(cyl_height)
)

# 4. Position cylinder so it intersects the middle of the square and extends through it
# The square is at Z=0..square_thickness, so put cylinder's base at Z=-(cyl_height - square_thickness)/2
cylinder_z = (square_thickness - cyl_height) / 2
cylinder = cylinder.translate((0, 0, cylinder_z))

# 5. Combine square and cylinder
assembly = square.union(cylinder)

# 6. Translate the entire assembly in Z by z_translate
assembly = assembly.translate((0, 0, z_translate))

# 7. Export to STL
assembly.val().exportStl("ToT.stl")