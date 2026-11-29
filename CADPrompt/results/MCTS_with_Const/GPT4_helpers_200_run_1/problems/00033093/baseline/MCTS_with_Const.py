import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
d_hole = 0.072899
radius_hole = d_hole / 2
# Positions from edges
left_offset = 0.252909
right_offset = 0.127776
top_offset = 0.595655

# Plate origin: center at (0,0,0), bottom face at z = -height/2
# Calculate hole X positions
x_left = -length/2 + left_offset
x_right = length/2 - right_offset
# Hole Y position (centered along width)
y_hole = 0
# Hole Z position (relative to bottom): top face at +height/2, so from there, offset down
top_face_z = height/2
z_hole = top_face_z - top_offset

# Create the plate
result = cq.Workplane('XY').box(length, width, height)

# Cut the two holes
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(x_left, y_hole), (x_right, y_hole)])
    .hole(d_hole, height)
)

result.val().exportStl("MCTS_with_Const.stl")