import cadquery as cq

# Parameters
length = 1.5
width = 0.40625
extrude_height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188  # not directly used per CoT
right_padding = 0.242228

# Create base plate
base_plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Hole positions
# Hole 1: centered along width, near one end (side_padding from x=0)
hole1_center = (side_padding, width / 2)
# Holes 2 and 3: near opposite end (right_padding from x=length), symmetrically padded from bottom/top
oh_x = length - right_padding
hole2_center = (oh_x, width_padding)            # bottom
hole3_center = (oh_x, width - width_padding)    # top

# Cut holes
solid = (
    base_plate
    .faces("+Z")
    .workplane()
    .pushPoints([hole1_center, hole2_center, hole3_center])
    .hole(hole_diameter)
)

# Translate so base aligns with Z=0
solid = solid.translate((0, 0, extrude_height / 2))

# Export to STL
solid.val().exportStl("Const.stl")