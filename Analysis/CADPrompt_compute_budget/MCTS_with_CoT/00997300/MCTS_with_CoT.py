import cadquery as cq
import math

# Main cylinder parameters
cyl_diameter = 1.5
cyl_height = 0.375

# Central hole parameters
central_hole_diameter = 0.1875

# Small holes parameters
small_hole_diameter = 0.1125
small_hole_offset = 0.24375
num_small_holes = 3

# Create the main cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)

# Cut central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(central_hole_diameter)

# Calculate positions for the 3 small holes in a triangular pattern
angles = [0, 120, 240]
for angle in angles:
    x = small_hole_offset * math.cos(math.radians(angle))
    y = small_hole_offset * math.sin(math.radians(angle))
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x, y)).hole(small_hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")