import cadquery as cq

# Step 1: Define the rectangular block base
given_length = 0.525
given_width = 0.75
given_height = 0.1125

# Create the rectangular base, centered at the origin
base = (
    cq.Workplane("XY")
    .box(given_length, given_width, given_height, centered=(True, True, False))
)

# Step 2: Sketch isosceles trapezium for the inverted prism profile
trapezium_base_long = given_length  # 0.525
trapezium_base_short = 0.3
trapezium_height = given_height     # 0.1125

# Trapezium points (longer base on top, shorter base on bottom), drawn on XY
# Place the shorter base (0.3) flush with one of the base's long edges (e.g., -Y side)
# We'll center the trapezium along X, and put its short base along Y = -given_width/2
trapezium_y_base = -given_width / 2    # Short base at -Y edge of base
trapezium_y_top = trapezium_y_base + trapezium_height  # Top of trapezium

# X coordinates for symmetry
x_short_left  = -trapezium_base_short / 2
x_short_right =  trapezium_base_short / 2
x_long_left   = -trapezium_base_long / 2
x_long_right  =  trapezium_base_long / 2

# Define the 4 corners of the trapezium profile (starting at short base, CCW)
trapezium_pts = [
    (x_short_left,  trapezium_y_base),                # Lower left (short base)
    (x_short_right, trapezium_y_base),                # Lower right (short base)
    (x_long_right,  trapezium_y_top),                 # Upper right (long base)
    (x_long_left,   trapezium_y_top)                  # Upper left (long base)
]

# Step 3 & 4: Sketch & extrude the trapezium along the width axis (Y)
prism = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(given_width)
)

# Step 5: Position the prism to be flush and aligned with the base block
# The prism's short base is at Y = -given_width/2, so after extrusion (along +Y),
# the prism occupies Y = -given_width/2 to +given_width/2 (same as the base block).
# The base of the prism (short base) is flush with the -Y edge of the base block.
# Now, to attach the prism to the top of the block (Z = given_height), we need to translate it up.
prism_aligned = prism.translate((0, 0, given_height))

# Union the base block and the inverted trapezoidal prism
result = base.union(prism_aligned)

# Export result
result.val().exportStl("Const.stl")