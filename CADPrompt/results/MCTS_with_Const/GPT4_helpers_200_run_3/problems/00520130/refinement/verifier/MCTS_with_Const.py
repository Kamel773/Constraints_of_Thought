import cadquery as cq

# Main rectangle dimensions
length = 1.05
width = 0.375
height = 0.9

# Side groove rectangle dimensions
side_length = 0.6
side_width = 0.15
side_height = height

# Create main body
base = cq.Workplane("XY").box(length, width, height)

# Calculate the offset for placing the grooves on the left and right faces
x_offset = (length / 2)
groove_offset = (side_width / 2)

# Left groove (attach to min X face, extrude outwards in -X)
left_groove = (
    base
    .faces("<X")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(side_length, side_width, centered=True)
    .extrude(-groove_offset)
)

# Right groove (attach to max X face, extrude outwards in +X)
right_groove = (
    left_groove
    .faces(">X")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(side_length, side_width, centered=True)
    .extrude(groove_offset)
)

result = right_groove
result.val().exportStl("MCTS_with_Const.stl")
