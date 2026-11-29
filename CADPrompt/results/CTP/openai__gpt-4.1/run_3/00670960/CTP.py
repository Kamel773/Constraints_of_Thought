import cadquery as cq
import math

rect_length = 0.75
rect_width = 0.605769
extrude_height = 0.018035
trapezium_base_length = 0.375
trapezium_side_length = 0.028846
trapezium_base_angle = 45
trapezium_offset = 0.02

# Rectangle (make a 2D sketch and extrude so it's a solid)
rectangle_solid = cq.Workplane('XY').rect(rect_length, rect_width).extrude(extrude_height)

# Trapezium geometry base (offset from rectangle)
base_x = rect_length / 2 + trapezium_offset
base_y = 0
angle_rad = math.radians(trapezium_base_angle)
dx = trapezium_side_length * math.cos(angle_rad)
dy = trapezium_side_length * math.sin(angle_rad)

# Trapezium points: P1 left base, P2 right base, P3 right top, P4 left top
p1 = (base_x - trapezium_base_length / 2, base_y)
p2 = (base_x + trapezium_base_length / 2, base_y)
p3 = (p2[0] - dx, base_y + dy)
p4 = (p1[0] + dx, base_y + dy)

# Create the trapezium wire and make a solid
trapezium_solid = cq.Workplane('XY').polyline([p1, p2, p3, p4]).close().extrude(extrude_height)

# Union the rectangle solid and trapezium solid
result = rectangle_solid.union(trapezium_solid)

# Export to STL
result.val().exportStl('CTP.stl')