import cadquery as cq

# Parameters
num_sides = 6
side_length = 1.5
extrude_height = 0.016238

# Calculate radius of circumscribed circle for hexagon
def get_hex_radius(side_length):
    # For a regular polygon: radius = side_length / (2 * sin(pi/n))
    import math
    return side_length / (2 * math.sin(math.pi / num_sides))

radius = get_hex_radius(side_length)

# Create 2D hexagon and extrude
result = (
    cq.Workplane("XY")
    .polygon(num_sides, radius)
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")