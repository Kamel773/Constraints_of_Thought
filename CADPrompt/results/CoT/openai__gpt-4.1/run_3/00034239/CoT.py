import cadquery as cq

# Dimensions
length = 1.5      # X-axis
width = 1.2       # Y-axis
height = 0.15     # Z-axis
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033  # Distance from edge of rectangle to center of small hole

# Create the main rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Positions for holes (centered on XY, Z at mid-thickness)
large_hole_pos = (0, 0)

# For small holes: offset from left and right along X, centered Y
half_length = length / 2
small_hole_x_offset = half_length - edge_offset  # Distance from center to hole center
small_hole_positions = [
    (-small_hole_x_offset, 0),  # Left
    ( small_hole_x_offset, 0)   # Right
]

# Cut the large central hole
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(large_hole_dia)
)

# Cut the two smaller holes
for xpos, ypos in small_hole_positions:
    result = (
        result.faces('>Z').workplane(centerOption='CenterOfMass')
        .pushPoints([(xpos, ypos)])
        .hole(small_hole_dia)
    )

# Export as STL
result.val().exportStl("CoT.stl")
