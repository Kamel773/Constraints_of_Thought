import cadquery as cq
import math

length = 0.75
width = 0.605769
thickness = 0.018035
trapezium_base = 0.375
trapezium_side_length = 0.028846
trapezium_base_angle = 45
trapezium_offset = 0.01

s = trapezium_side_length
a = math.radians(trapezium_base_angle)
dx = s * math.cos(a)
dy = s * math.sin(a)
left_base_x = trapezium_offset - trapezium_base / 2
right_base_x = trapezium_offset + trapezium_base / 2
base_y = -width / 2
left_top_x = left_base_x + dx
right_top_x = right_base_x - dx
top_y = base_y + dy

# Create main rectangle
rect_wp = cq.Workplane('XY').rect(length, width, centered=True).extrude(thickness)

# Create the trapezium (must be extruded to get a solid, not just a wire)
trapezium_profile = cq.Workplane('XY').polyline([
    (left_base_x, base_y),
    (right_base_x, base_y),
    (right_top_x, top_y),
    (left_top_x, top_y)
]).close().extrude(thickness)

# Union the solids
result = rect_wp.union(trapezium_profile)

# Export to STL
result.val().exportStl('CTP.stl')