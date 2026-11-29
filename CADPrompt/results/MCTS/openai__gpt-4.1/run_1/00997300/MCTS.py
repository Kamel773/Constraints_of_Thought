import cadquery as cq
import math

# Dimensions
cylinder_diameter = 1.5
cylinder_height = 0.375
center_hole_diameter = 0.1875
small_hole_diameter = 0.1125
small_hole_offset = 0.24375

# Create base cylinder
result = cq.Workplane("XY").circle(cylinder_diameter/2).extrude(cylinder_height)

# Cut central hole
result = result.faces(">Z").workplane(centerOption='CenterOfMass').hole(center_hole_diameter)

# Cut three smaller holes in a triangular pattern
angles = [0, 120, 240]
for angle in angles:
    x = small_hole_offset * math.cos(math.radians(angle))
    y = small_hole_offset * math.sin(math.radians(angle))
    result = result.faces(">Z").workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(small_hole_diameter)

# Export as STL
result.val().exportStl("MCTS.stl")