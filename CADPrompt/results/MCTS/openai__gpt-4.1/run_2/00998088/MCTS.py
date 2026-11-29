import cadquery as cq

# Main rectangle dimensions
main_length = 1.5
main_width = 0.413793
main_height = 0.031034

# Cutout rectangle dimensions
cutout_length = (main_length - 1.28276) / 2  # = 0.10862
cutout_width = main_width - 0.31034          # = 0.103453
fillet_radius = 0.025

# Position offsets for cutout rectangles (symmetrically placed)
cutout_y = 0  # Centered along width
left_cutout_x = -main_length / 2 + cutout_length / 2
right_cutout_x = main_length / 2 - cutout_length / 2
cutout_positions = [left_cutout_x, right_cutout_x]

# 1. Create the main plate
plate = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# 2. Create cutout profiles and perform cuts one at a time
object_with_cutouts = plate
for x in cutout_positions:
    # Create just the 2D profile, fillet vertices, then extrude
    cutout_profile = (
        cq.Workplane("XY")
        .center(x, 0)
        .rect(cutout_length, cutout_width)
        .vertices()
        .fillet(fillet_radius)
    )
    cutout = cutout_profile.extrude(main_height + 1e-3)
    object_with_cutouts = object_with_cutouts.cut(cutout)

# Export as STL
object_with_cutouts.val().exportStl("MCTS.stl")