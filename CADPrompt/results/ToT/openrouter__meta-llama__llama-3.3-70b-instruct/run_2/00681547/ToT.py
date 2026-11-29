# Import the necessary libraries
from cadquery import cq

# Create a new CADQuery workspace
wp = cq.Workplane("XY").rect(0.043025, 0.985934)

# Cut off the top two corners to form an irregular hexagon
hexagon = wp.intersect(cq.Workplane("XY").moveTo(0, 0.985934 - (0.985934 - 0.563939) / 2).lineTo(0.043025 / 2, 0.985934 - (0.985934 - 0.563939) / 2).lineTo(0.043025, 0.985934).lineTo(0.043025, 0).lineTo(0, 0).close())

# Extrude the hexagonal sketch by 1.39258 units to form the 3D tile
tile = hexagon.val()

tile.exportStl("ToT.stl")