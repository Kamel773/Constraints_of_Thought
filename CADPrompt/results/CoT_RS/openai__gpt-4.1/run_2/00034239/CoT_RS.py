import cadquery as cq

# Dimensions
length = 1.5        # X direction
width = 1.2         # Y direction
height = 0.15       # Z direction
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033

# Create the base rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate Z position for holes (centered vertically)
hole_z = 0  # Holes go all the way through, so start at center

# Central large hole (at center)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(large_hole_dia)
)

# X positions for small holes:
# Left hole: (-(length/2) + edge_offset + small_hole_radius)
# Right hole: ( +(length/2) - edge_offset - small_hole_radius)
small_hole_radius = small_hole_dia / 2
left_x = -(length/2) + edge_offset + small_hole_radius
right_x = (length/2) - edge_offset - small_hole_radius

y_pos = 0  # Centered in Y

# Drill left small hole
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(left_x, y_pos), (right_x, y_pos)])
    .hole(small_hole_dia)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
