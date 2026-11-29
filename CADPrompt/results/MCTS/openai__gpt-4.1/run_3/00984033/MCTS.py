import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2.0
num_holes = 3
first_hole_x = 0.446488
first_hole_y = 0.050167  # from the top edge
hole_spacing = hole_diameter + 0.050167  # center-to-center

# CadQuery works centered at (0, 0) on the XY plane
# So, compute translation offsets
x0 = -length/2  # left edge X
y0 = -width/2   # bottom edge Y

top_edge_y = y0 + width  # y coordinate of the top edge
holes = []
for i in range(num_holes):
    x = x0 + first_hole_x + i * hole_spacing
    y = top_edge_y - first_hole_y
    holes.append((x, y))

# Build plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut holes
for (hx, hy) in holes:
    result = (
        result.faces("+Z")
        .workplane(origin=(hx, hy, height))  # Fix is here: use origin, not centerOption
        .hole(hole_diameter)
    )

# Rotate the part 180 degrees around Z-axis
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Export as STL
result.val().exportStl("MCTS.stl")