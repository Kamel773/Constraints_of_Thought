import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_dia = 0.046875
side_pad = 0.048699
width_pad = 0.039062
left_pad = 0.242188
right_pad = 0.242228

# Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions
# Hole 1: centered along width, near one end (let's use the 'left' end)
hole1_x = -length/2 + left_pad
hole1_y = 0

# Holes 2 and 3: near opposite end (the 'right' end), symmetrically placed
total_right_pad = right_pad
# They are offset from the centerline in Y by (width/2 - side_pad - hole_dia/2)
hole2_x = length/2 - total_right_pad
hole2_y = width/2 - side_pad - hole_dia/2
hole3_x = hole2_x
hole3_y = -hole2_y

# Apply width padding to Y for all holes
hole1_y += width_pad if hole1_y >= 0 else -width_pad
hole2_y += width_pad if hole2_y >= 0 else -width_pad
hole3_y += width_pad if hole3_y >= 0 else -width_pad

# Add the holes
result = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y),
    ])
    .hole(hole_dia)
)

# Translate so the base is at Z=0
result = result.translate((0, 0, height/2))

# Export to STL
result.val().exportStl("CoT.stl")
