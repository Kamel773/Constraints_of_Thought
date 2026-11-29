import cadquery as cq

# Base rectangle
length = 1.05
width = 0.375
height = 0.9

base = cq.Workplane("XY").box(length, width, height)

# Dimensions for side rectangles
side_length = 0.6
side_width = 0.15
side_height = height

# Left face placement (min X face)
left_face = base.faces("<X")
left_rect = left_face.workplane(centerOption="CenterOfMass") \
    .center(0, 0) \
    .rect(side_length, side_width, centered=True) \
    .extrude(-side_width)

# Right face placement (max X face)
right_face = left_rect.faces(">X")
right_rect = right_face.workplane(centerOption="CenterOfMass") \
    .center(0, 0) \
    .rect(side_length, side_width, centered=True) \
    .extrude(side_width)

result = right_rect
result.val().exportStl("MCTS_with_Const.stl")