import cadquery as cq
import math

# Parameters
cyl_diam = 0.988192
cyl_height = 0.75
oct_diam = 0.79436
num_sides = 8

# Step 1: Create a sketch of a circle with the specified diameter
result = cq.Workplane('XY').circle(cyl_diam / 2)
# Step 2: Extrude to get the cylinder
result = result.extrude(cyl_height)
# Step 3: Create a sketch of a regular octagon on the top face
radius = oct_diam / 2
angle_step = 2 * math.pi / num_sides
oct_points = [
    (
        radius * math.cos(i * angle_step),
        radius * math.sin(i * angle_step)
    ) for i in range(num_sides)
]
result = result.faces('>Z').workplane().polyline(oct_points + [oct_points[0]]).close().cutThruAll()

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")