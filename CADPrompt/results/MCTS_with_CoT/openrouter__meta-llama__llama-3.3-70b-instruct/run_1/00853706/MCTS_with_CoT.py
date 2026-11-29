import cadquery as cq
from cadquery import Workplane
import math

# Create a hexagon with a side length of 1.15342 units and extrude it to a height of 0.249723 units as the base shape.
base_hex = Workplane("XY").polygon(6, 1.15342).extrude(0.249723)

# Create a second smaller hexagon with a side length of 0.865066 units and extrude it to a height of 0.199778 units on top of the base hexagon, slightly rotated to avoid vertex alignment.
second_hex = Workplane("XY").polygon(6, 0.865066).rotateAboutCenter((0,0,1), 10).extrude(0.199778)

# Create a third even smaller hexagon with a side length of 0.576711 units and extrude it to a height of 0.099889 units on top of the second hexagon, slightly rotated to avoid vertex alignment.
third_hex = Workplane("XY").polygon(6, 0.576711).rotateAboutCenter((0,0,1), 20).extrude(0.099889)

# Create a triangle with an effective radius of approximately 0.228054 units and extrude it to a height of 0.079911 units on top of the third hexagon.
triangle_side_length = 0.228054 * 2 * math.sin(math.pi/3)
top_triangle = Workplane("XY").polygon(3, triangle_side_length).rotateAboutCenter((0,0,1), 30).extrude(0.079911)

# Combine all shapes
top_triangle = top_triangle.translate((0,0,0.249723+0.199778+0.099889))
second_hex = second_hex.translate((0,0,0.249723))
third_hex = third_hex.translate((0,0,0.249723+0.199778))
result = base_hex.union(second_hex).union(third_hex).union(top_triangle)

# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")