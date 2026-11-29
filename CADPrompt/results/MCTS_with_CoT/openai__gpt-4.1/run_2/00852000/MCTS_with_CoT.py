import cadquery as cq

# Base square
base_length = 0.830095
base_height = 0.1703531
main = cq.Workplane('XY').rect(base_length, base_length).extrude(base_height)

# Hollow out inside from the top face
inner_square = 0.676879
hollow_depth = 0.105467
main = main.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(inner_square, inner_square).cutBlind(-hollow_depth)

# Centered bottom circle
center_circle_dia = 0.327945
center_circle_height = 0.105467
main = main.faces('<Z').workplane(centerOption='CenterOfBoundBox').circle(center_circle_dia/2).extrude(center_circle_height)

# Four top corner circles
corner_circle_dia = 0.25606
corner_circle_height = 0.094448
# Distance from center to place the circles (ensure they are near, but not at, the corners)
offset = (base_length/2) - (corner_circle_dia/2) - 0.05  # 0.05 is a small margin
positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]
for x, y in positions:
    main = main.faces('>Z').workplane(centerOption='CenterOfBoundBox').transformed(offset=cq.Vector(x, y, 0)).circle(corner_circle_dia/2).extrude(corner_circle_height)

main.val().exportStl("MCTS_with_CoT.stl")