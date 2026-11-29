import cadquery as cq

# Dimensions
total_length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Base rectangle (centered at origin)
part = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Z position for hole centers (middle of height)
hole_z = height / 2

# First hole: centered along width, near one end (let's pick -X end)
hole1_x = -total_length / 2 + side_padding
hole1_y = 0

# Second hole: near the other end, offset from edge and width
hole2_x = total_length / 2 - right_padding
hole2_y = width / 2 - width_padding

# Third hole: symmetric to second hole across the width center
hole3_x = total_length / 2 - left_padding
hole3_y = -width / 2 + width_padding

# Add holes
part = (
    part
    .faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ]).hole(hole_dia)
)

# Move the part up so the base aligns with Z=0
part = part.translate((0, 0, height/2))

# Export
part.val().exportStl("ToT.stl")