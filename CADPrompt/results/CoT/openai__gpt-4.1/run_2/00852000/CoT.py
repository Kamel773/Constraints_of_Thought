import cadquery as cq

# Parameters
overall_length = 0.830095
overall_width = 0.830095
overall_height = 0.1703531

inner_length = 0.676879
inner_width = 0.676879
inner_depth = 0.105467

bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467

corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448

# 1. Create the main square block
result = (
    cq.Workplane("XY")
    .box(overall_length, overall_width, overall_height, centered=(True, True, False))
)

# 2. Hollow out the inside by cutting a smaller square from the top (not all the way through)
result = (
    result.faces(">Z")
    .workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_width)
    .cutBlind(-inner_depth)
)

# 3. Add the small cylinder at the center bottom
result = (
    result.faces("<Z")
    .workplane(centerOption='CenterOfMass')
    .circle(bottom_cyl_dia / 2)
    .extrude(bottom_cyl_height)
)

# 4. Add four smaller cylinders at the corners on top of the square
# Calculate offset from center to each corner
corner_offset = (overall_length / 2 - corner_cyl_dia / 2 - 0.03)  # 0.03 units margin from edge
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]

for x, y in positions:
    result = (
        result.faces(">Z")
        .workplane(centerOption='CenterOfMass')
        .transformed(offset=(x, y, 0))
        .circle(corner_cyl_dia / 2)
        .extrude(corner_cyl_height)
    )

# Export to STL
result.val().exportStl("CoT.stl")
