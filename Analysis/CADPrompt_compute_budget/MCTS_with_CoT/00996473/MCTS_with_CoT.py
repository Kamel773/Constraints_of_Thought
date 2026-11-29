import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_pad = 0.048699
width_pad = 0.039062
left_pad = 0.242188
right_pad = 0.242228

# Create base rectangle and extrude
workplane = cq.Workplane("XY")
rect = workplane.rect(length, width).extrude(height)

# Hole positions
# First hole (centered along width, near one end, with side padding)
hole1_x = -length / 2 + side_pad
hole1_y = 0

# Second and third holes (symmetrically near opposite end, with left/right and width padding)
hole2_x = length / 2 - left_pad
hole3_x = length / 2 - right_pad
hole2_y = width / 2 - width_pad
hole3_y = -width / 2 + width_pad

# Drill holes
holes = [
    (hole1_x, hole1_y),
    (hole2_x, hole2_y),
    (hole3_x, hole3_y)
]

result = rect.faces(">Z").workplane()
for x, y in holes:
    result = result.pushPoints([(x, y)]).hole(hole_dia)

# Move so base is at Z=0 (center to base)
result = result.translate((0, 0, height / 2))

result.val().exportStl("MCTS_with_CoT.stl")