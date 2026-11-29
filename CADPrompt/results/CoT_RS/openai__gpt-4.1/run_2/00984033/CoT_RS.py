import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_dia = 0.301003
hole_radius = hole_dia / 2
num_holes = 3
hole_edge_dist_x = 0.446488  # from left edge to first hole center
hole_edge_dist_y = 0.050167  # from top edge to hole center
hole_spacing = hole_dia + 0.050167  # distance between centers of adjacent holes

# Create the base plate
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
)

# Calculate Y position (along width, centered)
y_pos = 0  # since plate is centered along Y

# Z position for hole centers (height direction)
z_pos = height - hole_edge_dist_y  # from bottom (since box is not centered along Z)

# Add holes
for i in range(num_holes):
    x_pos = hole_edge_dist_x + i * hole_spacing
    plate = (
        plate.faces(">Z")
        .workplane(origin=(x_pos, y_pos, z_pos))
        .hole(hole_dia)
    )

# Rotate 180 deg around Z-axis
final_part = plate.rotate((0,0,0), (0,0,1), 180)

# Export as STL
final_part.val().exportStl("CoT_RS.stl")
