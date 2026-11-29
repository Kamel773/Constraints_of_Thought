import cadquery as cq

# Parameters
total_length = 0.830095
total_width = 0.830095
total_height = 0.1703531
inner_length = 0.676879
inner_width = 0.676879
inner_depth = 0.105467
center_circle_dia = 0.327945
center_circle_height = 0.105467
corner_circle_dia = 0.25606
corner_circle_height = 0.094448

# Main square block
result = cq.Workplane("XY").box(total_length, total_width, total_height, centered=(True, True, False))

# Hollow inner square (cut from top)
result = result.faces(">Z").workplane(centerOption='CenterOfMass').rect(inner_length, inner_width).cutBlind(-inner_depth)

# Centered bottom circle (added)
result = result.faces("<Z").workplane(centerOption='CenterOfMass').circle(center_circle_dia/2).extrude(center_circle_height)

# Four corner circles on top
corner_offset = (total_length/2 - corner_circle_dia/2 - 0.05, total_width/2 - corner_circle_dia/2 - 0.05) # 0.05 units margin from edge
positions = [
    ( corner_offset[0],  corner_offset[1]),
    (-corner_offset[0],  corner_offset[1]),
    (-corner_offset[0], -corner_offset[1]),
    ( corner_offset[0], -corner_offset[1])
]

for pos in positions:
    result = result.faces(">Z").workplane(centerOption='CenterOfMass').transformed(offset=(pos[0], pos[1], 0)).circle(corner_circle_dia/2).extrude(corner_circle_height)

# Export to STL
result.val().exportStl("ToT.stl")