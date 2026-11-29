import cadquery as cq

# Step 1: Define main rectangle dimensions
main_length = 0.982759
main_width = 0.124138

# Step 2: Define cutout rectangle dimensions
cutout_length = 0.444828
cutout_width = main_width  # Same as main rectangle

# Calculate corner positions for cutouts
# Main rectangle is centered at (0,0), so its bottom left is:
# x = -main_length/2, y = -main_width/2

# Bottom left cutout rectangle position (aligned bottom left)
bl_cutout_center_x = (-main_length / 2) + (cutout_length / 2)
bl_cutout_center_y = 0  # since width is the same, it's at y=0

# Bottom right cutout rectangle position (aligned bottom right)
br_cutout_center_x = (main_length / 2) - (cutout_length / 2)
br_cutout_center_y = 0

# Main rectangle SOLID
main_solid = cq.Workplane("XY").rect(main_length, main_width).extrude(0.827586)

# Bottom left cutout SOLID
bl_cutout_solid = (
    cq.Workplane("XY")
    .center(bl_cutout_center_x, bl_cutout_center_y)
    .rect(cutout_length, cutout_width)
    .extrude(0.827586)
)
# Bottom right cutout SOLID
br_cutout_solid = (
    cq.Workplane("XY")
    .center(br_cutout_center_x, br_cutout_center_y)
    .rect(cutout_length, cutout_width)
    .extrude(0.827586)
)

# Subtract the cutouts from the main solid
solid = main_solid.cut(bl_cutout_solid).cut(br_cutout_solid)

# Step 6: Translate so it's centered in width (y), and z is adjusted
solid = solid.translate((0, -main_width/2, 0.077586))

# Export
solid.val().exportStl("Const.stl")