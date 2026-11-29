import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
hole_radius = hole_diameter / 2
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create base rectangle on XY, centered at (0,0)
wp = cq.Workplane('XY').rect(length, width).extrude(height)

# Calculate hole positions
# Rectangle spans: X in [-length/2, length/2], Y in [-width/2, width/2]

# Hole 1: Centered along width, near left end
hole1_x = -length/2 + left_padding
hole1_y = 0

# Hole 2: Near right end, offset from sides
hole2_x = length/2 - right_padding
hole2_y = width/2 - side_padding

# Hole 3: Symmetric to Hole 2 across X, but offset from opposite side
hole3_x = hole2_x
hole3_y = -width/2 + side_padding

# Place holes
holes = [
    (hole1_x, hole1_y),
    (hole2_x, hole2_y),
    (hole3_x, hole3_y)
]

for x, y in holes:
    wp = wp.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_diameter)

# Translate so that bottom of rectangle is at Z=0 (base aligns with origin)
wp = wp.translate((0, 0, height/2))

result = wp
result.val().exportStl("MCTS_with_Const.stl")
