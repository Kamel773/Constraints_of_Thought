import cadquery as cq

diameter = 0.955953
width = 0.295686
base_len = 0.163062
offset = 0.698688
trap_height = diameter - offset
circle_radius = diameter / 2
trap_y0 = circle_radius
trap_y1 = trap_y0 + trap_height
trapezium_pts = [
    (-base_len / 2, trap_y0),
    (base_len / 2, trap_y0),
    (base_len / 2, trap_y1),
    (-base_len / 2, trap_y1)
]

# First, extrude the base circle to make a solid
cyl = cq.Workplane('XY').circle(circle_radius).extrude(width)
# Extrude the trapezium profile to make a 'cutting' solid
trap = cq.Workplane('XY').polyline(trapezium_pts).close().extrude(width)
# Cut the trapezium solid from the base cylinder
result = cyl.cut(trap)

# Move the result as per original translation
result = result.translate((0, width / 2, -0.272116))

# Export as STL
result.val().exportStl('CoV.stl')