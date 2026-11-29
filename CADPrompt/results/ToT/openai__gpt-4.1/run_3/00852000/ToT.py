import cadquery as cq

# Parameters
total_length = 0.830095
total_width = 0.830095
total_height = 0.1703531
inner_length = 0.676879
inner_width = 0.676879
inner_cut_depth = 0.105467
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448

# Start with the main square block
result = (
    cq.Workplane("XY")
    .box(total_length, total_width, total_height, centered=(True, True, False))
)

# Hollow out the inside from the top (not through)
result = (
    result.faces(">Z").workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_width)
    .cutBlind(-inner_cut_depth)
)

# Add bottom-centered circle (cylinder)
result = (
    result.faces("<Z").workplane(centerOption='CenterOfMass')
    .circle(bottom_cyl_dia/2)
    .extrude(bottom_cyl_height)
)

# Positions for the 4 corner cylinders (centered near the corners on the top face)
corner_offset = (total_length - corner_cyl_dia) / 2 - 0.01  # Small margin from the edge
corner_z = total_height  # On top face
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset),
]

# Add four corner cylinders to the top face
for x, y in positions:
    result = (
        result.faces(">Z").workplane(centerOption='CenterOfMass')
        .transformed(offset=(x, y, 0))
        .circle(corner_cyl_dia/2)
        .extrude(corner_cyl_height)
    )

# Export to STL
result.val().exportStl("ToT.stl")