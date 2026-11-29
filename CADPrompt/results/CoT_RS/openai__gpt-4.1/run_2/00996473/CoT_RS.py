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
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions
# Hole 1: Centered along width, near one end (let's use 'left' end)
hole1_x = -length/2 + left_padding
hole1_y = 0

# Holes 2 and 3: Symmetrical near opposite ('right') end, with side and width padding
hole2_x = length/2 - right_padding
hole2_y = width/2 - side_padding
hole3_x = length/2 - right_padding
hole3_y = -width/2 + side_padding

# Apply width padding along Y for holes 2 and 3
hole2_y = hole2_y - width_padding/2
hole3_y = hole3_y + width_padding/2

# Drill the holes
result = (
    base.faces('>Z')
    .workplane()
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_dia)
)

# Translate so base is at Z=0 (move up by half the height)
final = result.translate((0, 0, height/2))

# Export as STL
final.val().exportStl('CoT_RS.stl')