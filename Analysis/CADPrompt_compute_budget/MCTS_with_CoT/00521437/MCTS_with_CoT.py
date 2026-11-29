import cadquery as cq

# Dimensions
base_length = 0.03547
base_width = 1.27689
base_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585
hole_padding = 0.047292
y_offset = 0.111555

# Base plate
result = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Calculate hole positions (Y direction)
holes_total_width = 2 * hole_width + hole_padding
hole1_center_y = -(hole_padding / 2 + hole_width / 2)
hole2_center_y = (hole_padding / 2 + hole_width / 2)

# Add holes (cut from the top face)
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([
        (0, hole1_center_y),
        (0, hole2_center_y)
    ])
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Center in Z and apply Y offset
z_center_offset = -base_height / 2
result = result.translate((0, y_offset, z_center_offset))

result.val().exportStl("MCTS_with_CoT.stl")