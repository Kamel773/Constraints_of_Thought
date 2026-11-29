import cadquery as cq

# Plate dimensions
length = 1.16102     # X direction
width = 0.0729       # Y direction
height = 1.5         # Z direction

# Hole parameters
hole_diameter = 0.072899
left_hole_offset = 0.252909   # from left edge (Xmin)
right_hole_offset = 0.127776  # from right edge (Xmax)
hole_y = width / 2            # centered in Y
hole_z = height - 0.595655    # from bottom (Z=0), since origin is at bottom

# Calculate X positions of holes
x_left = -length/2 + left_hole_offset
x_right = length/2 - right_hole_offset

# Create base plate
plate = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, False))
)

# Drill holes
result = (
    plate
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(x_left, 0), (x_right, 0)])
    .hole(hole_diameter, depth=height - hole_z)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")