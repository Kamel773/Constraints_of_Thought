import cadquery as cq

# Parameters
overall_size = 0.830095
square_height = 0.1703531
inner_square = 0.676879
inner_depth = 0.105467
center_cyl_dia = 0.327945
center_cyl_height = 0.105467
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448

# Base square
result = cq.Workplane('XY').box(overall_size, overall_size, square_height, centered=True)

# Hollow out (cut inner square from top, not through)
result = result.faces('>Z').workplane().center(0, 0).rect(inner_square, inner_square, centered=True).cutBlind(-inner_depth)

# Central cylinder at the bottom
result = result.faces('<Z').workplane().center(0, 0).circle(center_cyl_dia/2).extrude(center_cyl_height)

# Corner cylinders on top
corner_offset = (overall_size/2 - corner_cyl_dia/2 - 0.05)  # 0.05 units inset for clearance
positions = [
    (corner_offset, corner_offset),
    (-corner_offset, corner_offset),
    (-corner_offset, -corner_offset),
    (corner_offset, -corner_offset)
]
for x, y in positions:
    result = result.faces('>Z').workplane().center(x, y).circle(corner_cyl_dia/2).extrude(corner_cyl_height)

# Export
result.val().exportStl("CoT_RS.stl")