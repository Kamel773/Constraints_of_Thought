import cadquery as cq
import math

# Parameters
cyl_dia = 0.988192
cyl_height = 0.75
oct_dia = 0.79436  # across flats (inscribed diameter)
sides = 8

# Create base cylinder
result = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# Calculate circumscribed diameter for the polygon() method (across corners)
oct_circ_dia = oct_dia / math.cos(math.pi / sides)

# Cut octagonal hole all the way through from the bottom ("<Z")
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").polygon(sides, oct_circ_dia).cutBlind(cyl_height)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
