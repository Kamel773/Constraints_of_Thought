import cadquery as cq

# Dimensions
length = 1.5      # X direction
width = 1.2       # Y direction
height = 0.15     # Z direction

large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_spacing = 0.033

# Base rectangle
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Central large hole (centered)
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(large_hole_dia)
)

# Positions for small holes (along X axis, centered in Y)
small_hole_x_offset = (length / 2) - edge_spacing - (small_hole_dia / 2)
small_hole_positions = [
    (-small_hole_x_offset, 0),  # Left hole
    ( small_hole_x_offset, 0)   # Right hole
]

# Add the two small holes
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(small_hole_positions)
    .hole(small_hole_dia)
)

# Export to STL
result.val().exportStl("CoT.stl")