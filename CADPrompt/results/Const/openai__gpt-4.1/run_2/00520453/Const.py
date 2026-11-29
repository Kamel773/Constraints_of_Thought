import cadquery as cq

# Parameters
base_length = 0.95149  # X direction, base of the isosceles triangle
height = 0.15482      # Y direction, height from base to apex
thickness = 0.11183   # Z direction, extrusion thickness

# Calculate coordinates of the triangle vertices
# Place base horizontally along X axis, centered at origin
half_base = base_length / 2
apex_x = 0
apex_y = height / 2
base_y = -height / 2

# Vertices: base left, base right, apex (in XY plane)
vertices = [
    (-half_base, base_y),   # Left base vertex
    (half_base, base_y),    # Right base vertex
    (0, apex_y)             # Apex (top)
]

# Create a 2D triangle centered at origin
triangle = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Extrude the triangle along Z axis to make a 3D solid
solid = triangle.extrude(thickness)

# Export the result as STL
solid.val().exportStl("Const.stl")