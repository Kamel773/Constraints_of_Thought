import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
hole_to_edge_x = 0.446488  # Distance from left edge to center of first hole
hole_to_edge_y = 0.050167  # Distance from top edge to center of holes
hole_spacing = hole_diameter + 0.050167  # Center-to-center spacing along X

# Start building the plate
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))  # Bottom-front-left at (0,0,0)
)

# Cut the holes
for i in range(num_holes):
    x = hole_to_edge_x + i * hole_spacing
    y = 0  # Centered in width (since box is centered in Y)
    z = height - hole_to_edge_y  # Distance from top edge
    result = (
        result.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, z))
        .hole(hole_diameter)
    )

# Rotate the entire plate 180 degrees around Z axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Export as STL
result.val().exportStl("CoT.stl")
