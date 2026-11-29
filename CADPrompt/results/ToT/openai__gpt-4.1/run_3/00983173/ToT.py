import cadquery as cq

# Parameters
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches
hole_dia = 0.05  # inches
hole_offset = (square_size/2) - 0.1  # 0.1 inch from each edge
cyl_outer_dia = 1.0  # inches
cyl_inner_dia = 0.9375  # inches
cyl_height = 0.6875  # inches
z_translate = 0.03125  # inches

# Create the square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Add four holes near corners
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]
for pos in hole_positions:
    base = base.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([pos]).hole(hole_dia)

# Create hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia/2).circle(cyl_inner_dia/2)
    .extrude(cyl_height)
    .translate((0, 0, -square_thickness/2))  # So it intersects the middle of the square
)

# Combine base and cylinder
assembly = base.union(cylinder)

# Translate the whole assembly in Z
assembly = assembly.translate((0, 0, z_translate))

# Export as STL
assembly.val().exportStl("ToT.stl")