import cadquery as cq

# Parameters
top_length = 0.910569
base_length = 1.49593
trapezoid_height = 0.382114
extrude_width = 0.589754
x_shift = 0.026423

# Calculate half-lengths
half_top = top_length / 2
half_base = base_length / 2
half_height = trapezoid_height / 2

# Define the four vertices of the trapezoid (centered at origin, then shift)
points = [
    (-half_base + x_shift, -half_height),  # Bottom left
    ( half_base + x_shift, -half_height),  # Bottom right
    ( half_top + x_shift,  half_height),   # Top right
    (-half_top + x_shift,  half_height)    # Top left
]

# Build the trapezoidal prism
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_width, both=False)
)

# Export to STL
result.val().exportStl("ToT.stl")