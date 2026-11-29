import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
d_hole = 0.072899
radius_hole = d_hole / 2.0

# Offsets for holes
left_hole_from_left = 0.252909
right_hole_from_right = 0.127776
distance_from_top = 0.595655

# Plate origin is at (0,0), so center at (length/2, width/2)

# Y position is constant for both holes (mid-width)
y_pos = width / 2.0

# X positions
x_left = left_hole_from_left
x_right = length - right_hole_from_right

# Z position (distance from top edge)
z_hole = height - distance_from_top

# Create the plate
plate = cq.Workplane("XY").box(length, width, height)

# Cut the holes (from the top face, so holes go through the plate)
# Since the plate is centered at (0,0,0), need to adjust hole coordinates accordingly:
# Plate center at (0,0,0), so X: (-length/2) to (length/2), Z: (-height/2) to (height/2)
x_left_cq = x_left - length / 2.0
x_right_cq = x_right - length / 2.0
z_hole_cq = z_hole - height / 2.0

result = (
    plate
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([
        (x_left_cq, y_pos - width/2.0),
        (x_right_cq, y_pos - width/2.0)
    ])
    .hole(d_hole)
)

result.val().exportStl("ToT.stl")