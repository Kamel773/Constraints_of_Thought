import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
hole_radius = hole_diameter / 2

# Padding values
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create base rectangle
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole positions
# Hole 1: center-aligned near one end (let's use the 'left' end, positive Y)
hole1_x = -length/2 + left_padding
hole1_y = 0

# Holes 2 and 3: near the 'right' end, symmetrically placed along width, with side and width padding
hole2_x = length/2 - right_padding
hole2_y = width/2 - side_padding - hole_radius
hole3_x = length/2 - right_padding
hole3_y = -(width/2 - side_padding - hole_radius)

# Drill holes
part = (
    part
    .faces('>Z').workplane()
    .pushPoints([
        (hole1_x, hole1_y),
        (hole2_x, hole2_y),
        (hole3_x, hole3_y)
    ])
    .hole(hole_diameter)
)

# Translate so base is at Z=0
part = part.translate((0, 0, height / 2))

# Export as STL
part.val().exportStl("ToT.stl")