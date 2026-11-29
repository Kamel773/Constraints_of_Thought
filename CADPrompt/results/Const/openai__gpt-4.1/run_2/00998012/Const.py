import cadquery as cq

# Step 1: Create the rectangular base block
length = 0.9375
width = 1.5
base_height = 0.375

base = (
    cq.Workplane("XY")
    .box(length, width, base_height, centered=(True, True, False))
)

# Step 2: Define L-shape parameters
arm1_length = 0.234375  # short arm (x direction)
arm1_height = 0.328125  # both arms are this tall (y direction)
arm2_length = length    # long arm matches base length
arm2_height = 0.328125
L_shape_extrude_height = 0.328125

# Step 3: Create the L-shaped sketch on top of the base, aligned to one corner
# We'll start the L-shape from the top-front-left corner of the base
# The base is centered at (0,0), so find the top-front-left corner coordinates:
base_corner_x = -length / 2
base_corner_y = width / 2
base_top_z = base_height

# Build the L-shaped profile using a polyline
# Start at (0,0) in sketch-local coordinates, which maps to base_corner_x, base_corner_y
# Draw the L shape: along x (short arm), down y (short arm height), right x (long arm), up y (long arm height), left x (long arm - short arm), up y (short arm height), left x (short arm length)
L_profile = [
    (0, 0),  # Start at origin (corner)
    (arm1_length, 0),  # Right: short arm
    (arm1_length, -arm1_height),  # Down: short arm height
    (arm2_length, -arm1_height),  # Right: long arm
    (arm2_length, -arm1_height - arm2_height),  # Down: long arm height
    (0, -arm1_height - arm2_height),  # Left: back to x=0
    (0, 0)  # Close the profile
]

L_sketch = (
    cq.Workplane("XY")
    .moveTo(base_corner_x, base_corner_y)  # Move to the top-front-left corner of the base
    .polyline(L_profile)
    .close()
)

# Step 4: Extrude the L-shaped sketch upward
L_block = L_sketch.extrude(L_shape_extrude_height)

# Step 5: Combine base and L-block
assembly = base.union(L_block)

# Step 6: Center the entire structure about the XY plane (translate by base_height/2 downward)
final = assembly.translate((0, 0, -base_height/2))

# Export the result
final.val().exportStl("Const.stl")