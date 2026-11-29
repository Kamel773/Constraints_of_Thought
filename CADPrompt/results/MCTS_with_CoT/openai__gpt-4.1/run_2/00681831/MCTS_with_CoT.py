import cadquery as cq
import math
circle_diameter = 0.955953
circle_radius = circle_diameter / 2
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = circle_diameter - 0.698688
trapezium_bottom_y = circle_radius
trapezium_top_y = circle_radius - trapezium_height
base_half = trapezium_base / 2
top_half = trapezium_top / 2
p1 = (-base_half, trapezium_bottom_y)
p2 = (base_half, trapezium_bottom_y)
p3 = (top_half, trapezium_top_y)
p4 = (-top_half, trapezium_top_y)
wp = cq.Workplane("XY")
outer_circle = wp.circle(circle_radius)
trapezium = wp.polyline([p1, p2, p3, p4, p1]).close()
# Combine the circle and trapezium as a single 2D sketch, then extrude
sketch = cq.Workplane("XY").circle(circle_radius).polyline([p1, p2, p3, p4, p1]).close()
solid = sketch.extrude(width)
final = solid.translate((0, width/2, -0.272116))
final.val().exportStl("MCTS_with_CoT.stl")