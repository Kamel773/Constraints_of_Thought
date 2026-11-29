import cadquery as cq

# Parameters
cylinder_diameter = 0.955953
cylinder_width = 0.295686
trapezium_base_length = 0.163062
trapezium_top_length = 0.163062  # Equal to base length per instructions
offset = 0.698688
translate_y = cylinder_width / 2
translate_z = -0.272116

# Step 2: Calculate trapezium height
trapezium_height = cylinder_diameter - offset

# Step 1: Start a new workplane and draw the main circle
circle_sketch = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cylinder_diameter / 2)
)

# Step 3-4: Draw the trapezium at the top of the circle, centered horizontally
# The base of the trapezium is tangent to the topmost point of the circle at y = +radius
radius = cylinder_diameter / 2
trapezium_base_y = radius  # Y coordinate of the base (tangent to circle top)
trapezium_top_y = radius - trapezium_height  # Y coordinate of the top of the trapezium

# X coordinates for base and top (centered horizontally)
base_x1 = -trapezium_base_length / 2
base_x2 = trapezium_base_length / 2
top_x1 = -trapezium_top_length / 2
top_x2 = trapezium_top_length / 2

# Points of the trapezium (clockwise)
trapezium_pts = [
    (base_x1, trapezium_base_y),     # Left base
    (base_x2, trapezium_base_y),     # Right base
    (top_x2, trapezium_top_y),       # Right top
    (top_x1, trapezium_top_y)        # Left top
]

# --- Correction: Remove erroneous .cutBlind(0) and combine only in 3D ---
# Extrude the full circle (the main cylinder)
main_solid = circle_sketch.extrude(cylinder_width)

# Create a thin 3D trapezium shape to cut out
# We'll extrude it by the width of the cylinder (same as main)
trapezium_profile = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(cylinder_width)
)

# Subtract the trapezium solid from the cylinder
result = main_solid.cut(trapezium_profile)

# Translate the object as specified
result = result.translate((0, translate_y, translate_z))

# Export the result
result.val().exportStl("Const.stl")