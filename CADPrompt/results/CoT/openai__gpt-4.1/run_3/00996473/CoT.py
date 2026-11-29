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
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate Z position for holes (centered vertically)
hole_z = height / 2

# Hole positions:
# 1. Centered along width near one end (let's use the 'left' end)
hole1_x = -length / 2 + left_padding
hole1_y = 0
# 2. Symmetrical holes near the opposite ('right') end
hole2_x = length / 2 - right_padding
hole2_y = width / 2 - (side_padding + width_padding)
hole3_x = length / 2 - right_padding
hole3_y = -width / 2 + (side_padding + width_padding)

# Drill holes
result = (
    base
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_dia)
)

# Translate the part so that base is at Z=0
result = result.translate((0, 0, height / 2))

# Export to STL
result.val().exportStl("CoT.stl")
