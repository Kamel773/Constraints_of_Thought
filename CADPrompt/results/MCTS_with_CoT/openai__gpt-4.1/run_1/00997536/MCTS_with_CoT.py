import cadquery as cq
import math

# Parameters
cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436
num_sides = 8

# Step 1: Sketch the base circle
result = cq.Workplane('XY').circle(cyl_dia / 2)

# Step 2: Extrude to form the cylinder
result = result.extrude(cyl_height)

# Step 3: Create the octagonal hole (regular octagon inscribed in a circle of diameter oct_dia)
# The 'polygon' method takes the number of sides and the distance from center to vertex (radius)
oct_radius = oct_dia / 2
result = result.faces('>Z').workplane().polygon(num_sides, 2 * oct_radius).cutThruAll()

result.val().exportStl("MCTS_with_CoT.stl")