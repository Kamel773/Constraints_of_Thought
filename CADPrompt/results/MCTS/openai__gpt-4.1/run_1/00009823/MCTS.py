import cadquery as cq

# Sketch a regular hexagon with 6 sides, each measuring 1.5 units in length, on the XY plane
side_length = 1.5
num_sides = 6
extrude_height = 0.016238

# Calculate the circumscribed radius of the hexagon
def hex_radius(side):
    # radius = side / (2 * sin(pi/num_sides)), for regular polygon
    import math
    return side / (2 * math.sin(math.pi / num_sides))

radius = hex_radius(side_length)

result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
    .extrude(extrude_height)
)

# Export the result
result.val().exportStl("MCTS.stl")