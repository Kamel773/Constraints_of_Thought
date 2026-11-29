import cadquery as cq

# Dimensions
length = 1.5     # X direction
width = 1.2      # Y direction
height = 0.15    # Z direction
large_dia = 0.675
small_dia = 0.1968
edge_offset = 0.033

# Base rectangle (centered at origin)
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Central large hole (centered)
result = (
    result.faces("+Z")
    .workplane(centerOption='CenterOfBoundBox')
    .hole(large_dia)
)

# Calculate X positions for small holes (left and right of center)
# Distance from center to edge: length / 2
# Small hole center X: (length / 2) - edge_offset - (small_dia / 2)
x_offset = (length / 2) - edge_offset - (small_dia / 2)

# Add left and right small holes
y_pos = 0  # centered in Y
result = (
    result.faces("+Z").workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-x_offset, y_pos), (x_offset, y_pos)])
    .hole(small_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")