import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # Explicitly stated
trapezium_height = diameter - 0.698688

# Calculate the Y offset for the base of the trapezium (placed at the top of the circle)
radius = diameter / 2
trapezium_y_base = radius  # base is at the top edge of the circle
y_top = trapezium_y_base - trapezium_height  # the top of the trapezium is lower than the base

# The trapezium is centered in X, so X coordinates are symmetric
half_base = trapezium_base / 2
half_top = trapezium_top / 2

# Trapezium corners (from left base, right base, right top, left top)
trapezium_pts = [
    (-half_base, trapezium_y_base),
    (half_base, trapezium_y_base),
    (half_top, y_top),
    (-half_top, y_top)
]

# 1. Draw the main circle
sketch = (
    cq.Workplane("XY")
    .circle(diameter/2)
)

# 2. Cut the trapezium from the top of the circle (by creating the trapezium as a closed wire and using .cut)
# We'll achieve this by making a solid with a trapezium profile and cutting it from the circle extrusion

# -- Extrude the base circle to get a solid
base_solid = sketch.extrude(width)

# -- Create the trapezium as a wire, then extrude it enough to cut through the cylinder
trapezium_profile = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
)

# Extrude the trapezium as a cutting tool: extrude beyond the full width of the cylinder so it fully cuts through
trapezium_cut = trapezium_profile.extrude(width * 2, both=True)

# Cut the trapezium from the solid
result = base_solid.cut(trapezium_cut)

# 3. Move the object to center it as specified
# Translate by (0, width/2, -0.272116)
result = result.translate((0, width/2, -0.272116))

# 4. Export as STL
result.val().exportStl("MCTS.stl")