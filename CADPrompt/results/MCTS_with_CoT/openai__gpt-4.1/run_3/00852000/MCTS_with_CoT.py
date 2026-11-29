import cadquery as cq
base_length = 0.830095
base_height = 0.1703531
result = cq.Workplane('XY').rect(base_length, base_length).extrude(base_height)
pocket_length = 0.676879
pocket_depth = 0.105467
result = result.faces('+Z').workplane(centerOption='CenterOfMass').rect(pocket_length, pocket_length).cutBlind(-pocket_depth)
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
result = result.faces('-Z').workplane(centerOption='CenterOfMass').circle(bottom_cyl_dia/2).extrude(bottom_cyl_height)
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448
corner_offset = (base_length/2) - (corner_cyl_dia/2) - 0.01
top_corners = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
# Select a single face on +Z for each cylinder, not all +Z faces
for (x, y) in top_corners:
    wp = result.faces('+Z').val().workplane(centerOption='CenterOfMass').moveTo(x, y)
    result = wp.circle(corner_cyl_dia/2).extrude(corner_cyl_height, combine=True)
result.val().exportStl('MCTS_with_CoT.stl')