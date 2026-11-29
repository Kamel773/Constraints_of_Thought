import cadquery as cq

# Plate dimensions
length = 1.16102   # X direction
width = 0.0729    # Y direction
height = 1.5      # Z direction

# Hole parameters
d_hole = 0.072899   # hole diameter
r_hole = d_hole / 2

# Hole positions
# From the left edge (X= -length/2), left hole center is at 0.252909 units
x_left = -length/2 + 0.252909
# From the right edge (X= +length/2), right hole center is at length/2 - 0.127776
x_right = length/2 - 0.127776

# Both holes are the same Y (width) position, centered
hole_y = 0.0
# Both holes are the same Z position, measured from the top (Z= +height/2)
hole_z = height/2 - 0.595655

# Start modeling
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces(">Z").workplane()
    .pushPoints([(x_left, hole_y), (x_right, hole_y)])
    .hole(d_hole, height)
)

# Move holes down from top face
dz = hole_z - (height/2)  # shift workplane down by this amount
result = result.translate((0,0,dz))

# Export
result.val().exportStl("CoT.stl")
