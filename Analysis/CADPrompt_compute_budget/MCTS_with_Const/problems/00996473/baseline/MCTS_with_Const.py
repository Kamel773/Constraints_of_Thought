import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create base rectangle and extrude
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Hole positions (on XY plane, Z = any value)
# 1. Single hole near one end, centered on width
hole1_x = -length/2 + left_padding
hole1_y = 0
# 2. Two holes on the opposite end, symmetrically placed
hole23_x = length/2 - right_padding
hole2_y = width/2 - side_padding
hole3_y = -width/2 + side_padding

# Positions as tuples
hole_centers = [
    (hole1_x, hole1_y),
    (hole23_x, hole2_y),
    (hole23_x, hole3_y)
]

# Add holes
result = base.faces("<Z").workplane()
for x, y in hole_centers:
    result = result.pushPoints([(x, y)]).hole(hole_dia)

# Translate solid so that bottom face is at Z=0 (centered at +height/2)
result = result.translate((0, 0, height/2))

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
