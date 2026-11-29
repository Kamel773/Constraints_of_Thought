import cadquery as cq
import math

# Calculate the radius for the polygon
radius = 1.5 / (2 * 0.5 / math.sin(math.pi / 6))

# Create a hexagon polygon, extrude it, and export as STL
result = cq.Workplane('XY').polygon(6, radius).extrude(0.016238)
result.val().exportStl('CTP.stl')