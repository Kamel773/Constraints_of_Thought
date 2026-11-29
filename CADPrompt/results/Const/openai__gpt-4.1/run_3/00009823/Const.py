import cadquery as cq
import math

# Parameters
num_sides = 6
side_length = 1.5
extrusion_height = 0.016238

# Calculate the radius of the circumscribed circle for the hexagon
def polygon_radius(n_sides, side_length):
    # For a regular polygon: R = side_length / (2 * sin(pi / n))
    return side_length / (2 * math.sin(math.pi / n_sides))

radius = polygon_radius(num_sides, side_length)

# Create the hexagonal prism
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2*radius)
    .extrude(extrusion_height)
)

# Export the result as STL
result.val().exportStl("Const.stl")