import cadquery as cq

# Dimensions in meters
base_bottom = 0.767871
base_top = 1.04978
trapezoid_height = 0.576632
extrude_length = 0.012814

# Calculate half-widths for convenience
half_base_bottom = base_bottom / 2
half_base_top = base_top / 2
half_height = trapezoid_height / 2

# Define 2D points for centered isosceles trapezoid on XY plane
# Centered at (0,0):
# Bottom base at y = -half_height, Top base at y = +half_height
points = [
    (-half_base_bottom, -half_height),  # Left bottom
    (half_base_bottom, -half_height),   # Right bottom
    (half_base_top, half_height),       # Right top
    (-half_base_top, half_height)       # Left top
]

# Create the trapezoid profile
trapezoid = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude the trapezoid along the Z axis
solid = trapezoid.extrude(extrude_length)

# Rotate for required orientation (if specific angle is needed, modify here)
# As description is general, we apply a 90-degree rotation about X to orient the trapezoid vertically (if desired)
# Uncomment or adjust the next line if a different orientation is needed:
# solid = solid.rotate((0, 0, 0), (1, 0, 0), 90)

# Export to STL
solid.val().exportStl("MCTS.stl")