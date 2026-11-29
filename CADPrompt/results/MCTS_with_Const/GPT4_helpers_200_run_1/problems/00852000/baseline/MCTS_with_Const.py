import cadquery as cq
# Parameters
square_size = 0.830095
square_height = 0.1703531
pocket_size = 0.676879
pocket_depth = 0.105467
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448
# Create square base
result = cq.Workplane('XY').box(square_size, square_size, square_height)
# Cut centered square pocket from top face
result = result.faces('>Z').workplane().center(0, 0).rect(pocket_size, pocket_size).cutBlind(-pocket_depth)
# Add bottom-centered cylinder
result = result.faces('<Z').workplane().center(0, 0).circle(bottom_cyl_dia/2).extrude(bottom_cyl_height)
# Add four top corner cylinders
corner_offset = (square_size/2 - corner_cyl_dia/2 - 0.01)  # A small offset from edges
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
for x, y in positions:
    result = result.faces('>Z').workplane().center(x, y).circle(corner_cyl_dia/2).extrude(corner_cyl_height)
result.val().exportStl("MCTS_with_Const.stl")