import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
base_length = 0.163062
offset = 0.698688
trapezium_height = diameter - offset  # Height of the trapezium

# Start a 2D sketch on the XY plane
sketch = cq.Workplane("XY")

# Draw the main circle
sketch = sketch.circle(diameter/2)

# Calculate coordinates for the trapezium to remove from the top
base_y = diameter/2   # Center Y of the base (on the perimeter)
top_y = base_y - trapezium_height  # Y of the top of the trapezium
half_base = base_length / 2

# Define vertices of the trapezium
trapezium_pts = [
    (-half_base, base_y),
    (half_base, base_y),
    (half_base, top_y),
    (-half_base, top_y)
]

# Extrude the circle to get the cylinder
result = sketch.extrude(width)

# Cut the trapezium shape from the cylinder
trapezium_solid = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(width + 1)  # Extrude a bit more than cylinder width to ensure full cut
)

result = result.cut(trapezium_solid)

# Translate the cylinder as specified
result = result.translate((0, width/2, -0.272116))

# Export as STL
result.val().exportStl("CoT.stl")
