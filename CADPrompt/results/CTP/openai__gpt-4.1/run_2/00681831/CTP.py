import cadquery as cq

diameter = 0.955953
width = 0.295686
radius = diameter / 2
trapezium_base = 0.163062
trapezium_top = trapezium_base
trapezium_height = diameter - 0.698688
base_y = radius - trapezium_height / 2
half_base = trapezium_base / 2

# Define the points of the trapezium
left_base = (-half_base, base_y - trapezium_height / 2)
right_base = (half_base, base_y - trapezium_height / 2)
right_top = (half_base, base_y + trapezium_height / 2)
left_top = (-half_base, base_y + trapezium_height / 2)
trapezium_pts = [left_base, right_base, right_top, left_top, left_base]

# Create a circle, then extrude to get a solid
circle_solid = cq.Workplane('XY').circle(radius).extrude(width)

# Create a trapezium prism for cutting
trapezium_solid = cq.Workplane('XY').polyline(trapezium_pts).close().extrude(width + 0.01)

# Cut the trapezium from the circle extrude
result = circle_solid.cut(trapezium_solid)

# Translate to match previous placement
result = result.translate((0, width / 2, -0.272116))

# Export to STL
result.val().exportStl('CTP.stl')