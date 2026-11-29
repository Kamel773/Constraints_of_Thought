import cadquery as cq
import math

# Parameters
cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436  # Distance across flats (inscribed diameter)
sides = 8

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# Create regular octagon inscribed in a circle (across flats = oct_dia)
# The polygon() method in CadQuery uses the circumscribed circle (across corners)
# Across corners D = d / cos(pi/8), where d = across flats (inscribed)
oct_corner_dia = oct_dia / math.cos(math.pi / sides)

# Cut the octagonal hole through the cylinder
result = result.faces(">Z").workplane().polygon(sides, oct_corner_dia).cutThruAll()

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")