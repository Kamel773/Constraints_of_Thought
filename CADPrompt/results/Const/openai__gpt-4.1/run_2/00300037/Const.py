import cadquery as cq

# === PARAMETERS ===
U_length = 0.75          # total length of the U shape along X
U_width = 0.199115       # overall width of the U shape along Y
U_thickness = 0.165929   # extrusion along Z

# Cutout parameters (to form the U)
leg_width = 0.126106     # width of each U-leg (same as the square width)
cutout_width = U_length - 2*leg_width  # central cutout width
cutout_height = 0.120    # height into the rectangle to cut out (must be < U_width)

# Square parameters
sq_width = 0.126106
sq_height = 0.225664
sq_overlap = 0.03  # amount that the square overlaps into the U along Y

# === STEP 1 & 2: Draw U shape ===
# Start with the overall rectangle and cut the center
base = (
    cq.Workplane("XY")
    .rect(U_length, U_width)
    .extrude(U_thickness)
)

# The cutout: make a sketch and cut through the base
cutout = (
    cq.Workplane("XY")
    .center(0, -(U_width/2 - cutout_height/2))   # cutout is at the bottom center
    .rect(cutout_width, cutout_height)
    .extrude(U_thickness + 1e-3)   # ensure the cutout goes all the way through
)

u_solid = base.cut(cutout)

# === STEP 4 & 5: Draw squares at corners ===
# Left square: bottom left, slightly overlapping
left_sq_x = -U_length/2 + sq_width/2  # X position
left_sq_y = -U_width/2 - (sq_height - sq_overlap)/2  # Y position, so that it overlaps
left_square = (
    cq.Workplane("XY")
    .center(left_sq_x, left_sq_y)
    .rect(sq_width, sq_height)
    .extrude(U_thickness)
)

# Right square: bottom right, slightly overlapping
right_sq_x = U_length/2 - sq_width/2
right_sq_y = -U_width/2 - (sq_height - sq_overlap)/2
right_square = (
    cq.Workplane("XY")
    .center(right_sq_x, right_sq_y)
    .rect(sq_width, sq_height)
    .extrude(U_thickness)
)

# === STEP 7: Fuse the parts ===
result = u_solid.union(left_square).union(right_square)

# Export STL
result.val().exportStl("Const.stl")