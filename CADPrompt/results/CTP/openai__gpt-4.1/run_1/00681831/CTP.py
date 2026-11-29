import cadquery as cq

diameter = 0.955953
width = 0.295686
radius = diameter / 2
trapezium_base = 0.163062
trapezium_top_length = trapezium_base
trapezium_offset = 0.698688
trapezium_height = diameter - trapezium_offset
A = (-trapezium_base / 2, radius)
B = (trapezium_base / 2, radius)
C = (trapezium_top_length / 2, radius - trapezium_height)
D = (-trapezium_top_length / 2, radius - trapezium_height)

# First, create the base solid (the circle), extrude it, then cut the trapezium slot
base = cq.Workplane('XY').circle(radius).extrude(width)
trapezium = cq.Workplane('XY').polyline([A, B, C, D, A]).close().extrude(width+0.002)

result = base.cut(trapezium.translate((0, 0, -0.001)))

result.val().exportStl('CTP.stl')