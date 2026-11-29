import cadquery as cq

# Plate dimensions
length = 1.16102   # along X
width = 0.0729     # along Y
height = 1.5       # along Z

# Hole parameters
hole_dia = 0.072899
# Vertical position from top edge
hole_top_offset = 0.595655
# Hole offsets from left and right edges
left_hole_offset = 0.252909
right_hole_offset = 0.127776

# Compute Y coordinate for holes (assuming plate is centered at (0,0) in XY)
hole_y = (width / 2)  # Centered along width

# Compute X coordinates for the holes
# Left hole: left edge is at x = -length/2
x_left_hole = -length/2 + left_hole_offset
# Right hole: right edge is at x = +length/2
x_right_hole = length/2 - right_hole_offset

# Compute Z coordinate for holes (up from bottom face)
hole_z = height - hole_top_offset

# Start modeling
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces("+Z").workplane(centerOption="CenterOfMass")
    # Cut left hole
    .pushPoints([(x_left_hole, 0)])
    .hole(hole_dia)
    # Cut right hole
    .pushPoints([(x_right_hole, 0)])
    .hole(hole_dia)
)

result.val().exportStl("CoT.stl")