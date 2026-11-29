import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Start by making the rectangular base
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Hole positions:
# - One hole centered along the width, near one end (let's use the 'left' end, with left_padding)
# - Two holes near the opposite end (the 'right' end), symmetric along the width, set in from the edges by side_padding and width_padding

# Compute Z for the hole centers (all on top face)
hole_z = height / 2  # since we'll move base up later, holes stay at the 'top' face

# First hole (left, centered width)
hole1_x = -length/2 + left_padding
hole1_y = 0

# The other two holes (right, symmetric along width)
hole2_x = length/2 - right_padding
hole2_y =  width/2 - side_padding - width_padding / 2

hole3_x = hole2_x
hole3_y = -width/2 + side_padding + width_padding / 2

# Add the three holes
part = (
    part.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_diameter)
)

# Translate part so base is at Z=0 (move up by height/2)
part = part.translate((0, 0, height/2))

# Export as STL
part.val().exportStl("MCTS.stl")