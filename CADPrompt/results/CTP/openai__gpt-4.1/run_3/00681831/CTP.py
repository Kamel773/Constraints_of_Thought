import cadquery as cq

diameter = 0.955953
width = 0.295686
base_length = 0.163062
top_length = base_length
offset = 0.698688
height_trap = diameter - offset
translate_z = -0.272116

# Create the circle as a solid disk
circle_solid = cq.Workplane('XY').circle(diameter / 2).extrude(width)

y_base = diameter / 2
y_top = y_base - height_trap
trapezium_pts = [
    (-base_length / 2, y_base),
    (base_length / 2, y_base),
    (top_length / 2, y_top),
    (-top_length / 2, y_top)
]
# Create the trapezium as a wire and make it into a solid extrusion
trapezium_profile = cq.Workplane('XY').polyline(trapezium_pts).close()
trapezium_solid = trapezium_profile.extrude(width)

# Cut the trapezium shape from the circle solid
result = circle_solid.cut(trapezium_solid).translate((0, width/2, translate_z))

# Export to STL
result.val().exportStl('CTP.stl')