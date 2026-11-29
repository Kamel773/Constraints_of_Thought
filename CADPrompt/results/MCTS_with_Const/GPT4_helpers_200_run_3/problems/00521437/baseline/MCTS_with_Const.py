import cadquery as cq

# Base rectangle dimensions
length = 0.03547
width = 1.27689
height = 0.14188

# Hole rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_depth = 0.094585

# Padding between holes
hole_padding = 0.047292

# Offset in y-direction
y_offset = 0.111555

# Calculate positions for holes (centered, symmetric)
hole_total_width = 2 * hole_width + hole_padding
hole1_y = (hole_width + hole_padding) / 2
hole2_y = -hole1_y

# Create base plate
plate = cq.Workplane("XY").box(length, width, height)

# Cut two symmetric holes on top face, not touching edges or each other
plate = (
    plate
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, hole1_y)
    .rect(hole_length, hole_width, centered=True)
    .center(0, -2 * hole1_y)
    .rect(hole_length, hole_width, centered=True)
    .cutBlind(-hole_depth)
)

# Center in x and z, offset in y
result = plate.translate((0, y_offset, -height / 2))

result.val().exportStl("MCTS_with_Const.stl")