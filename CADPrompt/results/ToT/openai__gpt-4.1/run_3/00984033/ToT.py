import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
diameter = 0.301003
radius = diameter / 2
num_holes = 3
# Distance from left edge to center of first hole
first_hole_x = 0.446488
# Distance from top edge to center of holes
top_edge_to_center = 0.050167
# Spacing between centers of holes
hole_spacing = diameter + 0.050167

# Create base plate
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate Y position (centered on width)
y_pos = 0  # since plate is centered on Y
# Calculate Z position of holes (from bottom face)
z_pos = height - top_edge_to_center

# Calculate X positions for the 3 holes
hole_centers = [first_hole_x + i * hole_spacing for i in range(num_holes)]
hole_centers = [x - (length / 2) for x in hole_centers]  # adjust for centered plate

# Cut holes
for x in hole_centers:
    plate = (
        plate.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y_pos)])
        .hole(diameter, depth=height)
    )

# Rotate 180 degrees about Z axis
plate = plate.rotate((0,0,0), (0,0,1), 180)

# Export STL
plate.val().exportStl("ToT.stl")