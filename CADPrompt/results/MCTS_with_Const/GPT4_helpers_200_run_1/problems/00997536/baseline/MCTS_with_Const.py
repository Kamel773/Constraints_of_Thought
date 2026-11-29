import cadquery as cq
import math

# Parameters
cylinder_diameter = 0.988192
cylinder_height = 0.75
octagon_diameter = 0.79436
num_sides = 8

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# Calculate octagon points (inscribed in a circle with specified diameter)
octagon_radius = octagon_diameter / 2
angle_step = 2 * math.pi / num_sides
octagon_pts = [
    (
        octagon_radius * math.cos(i * angle_step),
        octagon_radius * math.sin(i * angle_step)
    ) for i in range(num_sides)
]

# Cut the octagonal hole through the entire cylinder
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polyline(octagon_pts)
    .close()
    .cutBlind(-cylinder_height)
)

result.val().exportStl("MCTS_with_Const.stl")