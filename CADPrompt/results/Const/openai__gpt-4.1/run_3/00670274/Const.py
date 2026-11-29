import cadquery as cq

# Step 1: Define dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_side = 0.090822
cutout_height = height  # As deep as the rectangle

# Step 2: Create the main rectangle (box)
main_body = cq.Workplane("XY").box(length, width, height)

# Convenience for later: rectangle's extents (centered at origin)
half_length = length / 2
half_width = width / 2
half_cutout = cutout_side / 2

# Step 3-6: Positions for cutouts at each corner
# The main_body is centered at (0, 0, 0)
# So min_x = -half_length, max_x = +half_length
#     min_y = -half_width,  max_y = +half_width

cutout_z = -height / 2 + cutout_height / 2  # Cutouts at same Z as main body's bottom face

# Corner 1: Bottom-left
cutout1_pos = (-half_length + half_cutout, -half_width + half_cutout, cutout_z)
# Corner 2: Bottom-right
cutout2_pos = ( half_length - half_cutout, -half_width + half_cutout, cutout_z)
# Corner 3: Top-left
cutout3_pos = (-half_length + half_cutout,  half_width - half_cutout, cutout_z)
# Corner 4: Top-right
cutout4_pos = ( half_length - half_cutout,  half_width - half_cutout, cutout_z)

# Step 2: Create the cutout cube
cutout = cq.Workplane("XY").box(cutout_side, cutout_side, cutout_height)

# Step 3-6: Position and move each cutout
cutout_1 = cutout.translate(cutout1_pos)
cutout_2 = cutout.translate(cutout2_pos)
cutout_3 = cutout.translate(cutout3_pos)
cutout_4 = cutout.translate(cutout4_pos)

# Step 7: Subtract all four cutouts from the main body
final_object = main_body.cut(cutout_1).cut(cutout_2).cut(cutout_3).cut(cutout_4)

# Export as STL
final_object.val().exportStl("Const.stl")