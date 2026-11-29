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

# Create an octagonal prism for subtraction
oct_radius = octagon_diameter / 2
angle_step = 2 * math.pi / num_sides
oct_pts = [
    (
        oct_radius * math.cos(i * angle_step),
        oct_radius * math.sin(i * angle_step)
    ) for i in range(num_sides)
]

# Create the octagonal prism (slightly longer to ensure through cut)
oct_prism = (
    cq.Workplane("XY")
    .polyline(oct_pts)
    .close()
    .extrude(cylinder_height + 0.1)
)

# Subtract the octagonal prism from the cylinder (centered)
result = result.cut(oct_prism)

result.val().exportStl("MCTS_with_Const.stl")
