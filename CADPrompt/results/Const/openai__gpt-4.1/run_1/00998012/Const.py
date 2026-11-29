import cadquery as cq

# Dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape parameters
l_arm1_length = 0.234375  # short arm (x-direction)
l_arm1_height = 0.328125  # short arm (y-direction)
l_arm2_length = base_length  # long arm (x-direction)
l_extrude_height = 0.328125  # Extrude height for L shape

# Step 1 & 2: Create base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 3: Create L-shape as union of rectangles on the top face
l_origin_x = -base_length/2
l_origin_y = -base_width/2

# Instead of using .sketch().segment(), use wire() and make two rectangles, then union
L_profile = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    # Vertical arm rectangle (short arm)
    .rect(l_arm1_length, l_arm1_height, centered=False)
        .transformed(offset=(0, 0))
    # Horizontal arm rectangle (long arm)
    .rect(l_arm2_length, l_arm1_height, centered=False)
        .transformed(offset=(0, 0))
    # Union the two rectangles using each() and combine
    .combine()
)

# Move the L profile into correct position
# Translate the profile by l_origin_x, l_origin_y
L_profile = L_profile.translate((l_origin_x, l_origin_y, 0))

# Step 5: Extrude the L-shape from the base's top face
L_block = base.union(
    L_profile.extrude(l_extrude_height)
)

# Step 6: Translate the whole object up so the base is centered on Z=0
final = L_block.translate((0, 0, base_height/2))

# Export STL
final.val().exportStl("Const.stl")