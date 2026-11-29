import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
x0 = 0.446488  # Distance from left edge to first hole center
edge_offset = 0.050167  # Distance from top edge to holes
hole_spacing = hole_diameter + edge_offset  # Center-to-center spacing

# Create the base plate (centered at (0,0,0) by default)
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate top left corner (CadQuery box is centered on XY)
x_left = -length/2
y_top = width/2
z_top = height

# Calculate hole centers
hole_centers = [
    (x_left + x0 + i * hole_spacing, y_top - width/2, z_top - edge_offset)
    for i in range(num_holes)
]

# Switch to top face and cut holes
wp = plate.faces(">Z")
for i, (xc, yc, zc) in enumerate(hole_centers):
    # On the top face, (0,0) is at the center, so we need X and Y only
    x_hole = x_left + x0 + i * hole_spacing
    y_hole = 0  # Centered along width
    wp = wp.workplane(centerOption="CenterOfMass").transformed(offset=(x_hole, y_hole, 0)).hole(hole_diameter)

# Rotate 180 degrees around Z-axis
final_part = wp.rotate((0, 0, 0), (0, 0, 1), 180)

# Export to STL
final_part.val().exportStl("CoT_RS.stl")