import cadquery as cq

# Dimensions (in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.15  # Distance from each edge to hole center

cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875

z_translate = 0.03125

# Create the square base
base = (cq.Workplane('XY')
        .rect(square_size, square_size)
        .extrude(square_thickness))

# Positions for the 4 corner holes
hole_positions = [
    ( (square_size/2 - hole_offset),  (square_size/2 - hole_offset)),
    (-(square_size/2 - hole_offset),  (square_size/2 - hole_offset)),
    ( (square_size/2 - hole_offset), -(square_size/2 - hole_offset)),
    (-(square_size/2 - hole_offset), -(square_size/2 - hole_offset)),
]

# Drill holes
for x, y in hole_positions:
    base = (base.faces('>Z')
                .workplane(centerOption='CenterOfMass')
                .pushPoints([(x, y)])
                .hole(hole_diameter))

# Create hollow cylinder (tube)
cylinder = (cq.Workplane('XY')
            .circle(cyl_outer_dia/2)
            .circle(cyl_inner_dia/2)
            .extrude(cyl_height))

# Align cylinder so that it passes through the square, centered
# The bottom of the square is at Z=0, so cylinder base should start at - (cyl_height/2 - square_thickness/2)
# But since the cylinder needs to extend through the square, simply center its base at (0,0,0)

# We'll move the base so that the cylinder is centered on the square
# (they are both centered at XY origin)

# Union both parts
assembly = base.union(cylinder)

# Translate the whole assembly slightly in Z
assembly = assembly.translate((0, 0, z_translate))

# Export to STL
assembly.val().exportStl("ToT.stl")