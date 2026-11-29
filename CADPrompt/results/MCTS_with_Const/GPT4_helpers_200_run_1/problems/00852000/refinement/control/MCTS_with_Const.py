import cadquery as cq
square_size = 0.830095
square_height = 0.1703531
pocket_size = 0.676879
pocket_depth = 0.105467
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448
result = cq.Workplane('XY').box(square_size, square_size, square_height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(pocket_size, pocket_size).cutBlind(-pocket_depth)
result = result.faces('<Z').workplane(centerOption='CenterOfMass').center(0, 0).circle(bottom_cyl_dia/2).extrude(bottom_cyl_height)
edge_clearance = 0.01
corner_offset = (square_size/2 - corner_cyl_dia/2 - edge_clearance)
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
for x, y in positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(x, y).circle(corner_cyl_dia/2).extrude(corner_cyl_height)
result.val().exportStl("MCTS_with_Const.stl")
