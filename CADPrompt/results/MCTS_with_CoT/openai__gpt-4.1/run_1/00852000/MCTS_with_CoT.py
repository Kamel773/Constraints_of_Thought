import cadquery as cq

# Parameters
base_size = 0.830095
base_height = 0.1703531
pocket_size = 0.676879
pocket_depth = 0.105467
center_circle_dia = 0.327945
center_circle_height = 0.105467
corner_circle_dia = 0.25606
corner_circle_height = 0.094448

# Create base square
result = cq.Workplane('XY').box(base_size, base_size, base_height, centered=(True, True, False))

# Cut centered square pocket from top
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0,0).rect(pocket_size, pocket_size).cutBlind(-pocket_depth)

# Add small circle at bottom center
result = result.faces('<Z').workplane(centerOption='CenterOfMass').center(0,0).circle(center_circle_dia/2).extrude(center_circle_height)

# Positions for corner circles (relative to center)
offset = (base_size/2 - corner_circle_dia/2 - 0.02)  # 0.02 units in from each edge for clearance
positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Add four corner circles on top face
for x, y in positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(x, y).circle(corner_circle_dia/2).extrude(corner_circle_height)

result.val().exportStl("MCTS_with_CoT.stl")