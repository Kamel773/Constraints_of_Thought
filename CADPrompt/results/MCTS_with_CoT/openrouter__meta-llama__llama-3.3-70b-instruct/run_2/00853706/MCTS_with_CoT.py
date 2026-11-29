import cadquery as cq
from cadquery import Solid
import math
# Create the base hexagon
base_hex = (cq.Workplane("XY")
              .polygon(6, 1.15342)
              .extrude(0.249723))
# Create the second smaller hexagon slightly rotated
top_hex_1 = (cq.Workplane("XY")
               .transformed(rotate=(0, 0, 10))
               .polygon(6, 0.865066)
               .extrude(0.199778))
# Create the third even smaller hexagon slightly differently rotated
top_hex_2 = (cq.Workplane("XY")
               .transformed(rotate=(0, 0, 20))
               .polygon(6, 0.576711)
               .extrude(0.099889))
# Create the triangle with an effective radius of approximately 0.228054 units
# The side length of an equilateral triangle is related to its effective radius by the formula: side_length = radius * sqrt(3)
triangle_side_length = 0.228054 * math.sqrt(3)
# Slightly rotate the triangle to avoid vertex alignment
triangle = (cq.Workplane("XY")
               .transformed(rotate=(0, 0, 30))
               .polygon(3, triangle_side_length)
               .extrude(0.079911))
# Combine all the shapes
top_hex_1 = base_hex.union(top_hex_1)
top_hex_2 = top_hex_1.union(top_hex_2)
result = top_hex_2.union(triangle)
# Export the final solid as an STL file
result.val().exportStl("MCTS_with_CoT.stl")