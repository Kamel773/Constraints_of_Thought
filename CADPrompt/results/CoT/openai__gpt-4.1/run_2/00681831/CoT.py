import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trap_base = 0.163062
trap_top = 0.163062  # Isosceles
trap_height = diameter - 0.698688  # height of trapezium

# Calculate trapezium position (centered at top of circle)
circle_radius = diameter / 2
trap_y = circle_radius - (trap_height / 2)  # Center trapezium vertically at top edge

# Create the base circle sketch
sketch = (
    cq.Sketch()
    .circle(circle_radius)
)

# Trapezium points (centered at top of circle)
trap_left_x = -trap_base / 2
trap_right_x = trap_base / 2
trap_top_y = circle_radius
trap_bot_y = circle_radius - trap_height

trapezium_pts = [
    (trap_left_x, trap_bot_y),
    (trap_left_x, trap_top_y),
    (trap_right_x, trap_top_y),
    (trap_right_x, trap_bot_y),
]

# Cut out the trapezium (remove)
sketch = sketch.vertices(trapezium_pts).polygon(trapezium_pts, mode='s')

# Extrude the sketch
result = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(width)
)

# Translate by (0, width/2, -0.272116)
result = result.translate((0, width / 2, -0.272116))

# Export to STL
result.val().exportStl("CoT.stl")