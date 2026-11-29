import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
offset = 0.698688

# Calculate the height of the trapezium
trapezium_height = diameter - offset  # = 0.257265

# Center coordinates
circle_center = (0, 0)

# Y position for the top of the circle (since circle is centered at origin)
circle_top_y = diameter / 2
# Y position for the base of the trapezium (just inside the top of the circle)
trapezium_base_y = circle_top_y - trapezium_height

# The trapezium is isosceles and centered at X=0
half_base = trapezium_base / 2

# Create the base sketch: a circle
sketch = (
    cq.Workplane("XY")
    .circle(diameter / 2)
)

# Define the trapezium as a rectangle (since top and base are equal)
trapezium_points = [
    (-half_base, trapezium_base_y),  # Bottom left
    (half_base, trapezium_base_y),   # Bottom right
    (half_base, circle_top_y),       # Top right
    (-half_base, circle_top_y),      # Top left
]

# The fix: extrude first, then cut the trapezium prism from the solid
# Extrude the circle to create a solid
solid = sketch.extrude(width)

# Create a trapezium prism to cut away
trapezium_wire = cq.Workplane("XY").polyline(trapezium_points).close()
trapezium_prism = trapezium_wire.extrude(width + 1)  # Make sure it's thick enough

# Align the prism to the base solid
# (It is already aligned in XY, just ensure Z alignment if needed)

# Cut the trapezium prism from the solid
final_obj = solid.cut(trapezium_prism)

# Translate to center as specified
final_obj = final_obj.translate((0, width/2, -0.272116))

# Export as STL
final_obj.val().exportStl("CoT.stl")
