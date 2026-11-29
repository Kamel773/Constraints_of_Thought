import cadquery as cq

# Main prism dimensions
main_length = 0.75
main_width = 0.28043
main_height = 0.02045

# Cut-out dimensions
cut_length = 0.318403
cut_width = 0.157741
# The cut-out is to be offset along the width direction by 0.021963 units above the width midpoint
cut_offset_w = 0.021963

# Create the main rectangular prism centered at the origin
main = cq.Workplane('XY').box(main_length, main_width, main_height)

# Calculate the position for the cut-out rectangle on the top face
# Centered along length (X)
cut_center_x = 0.0
# Centered along width (Y), but offset above the midpoint by cut_offset_w
cut_center_y = cut_offset_w
# The top face of the box in Z is at +main_height/2
cut_center_z = main_height/2 + 0.001  # slight offset above the face to ensure proper cut

# Make the cut-out sketch, extrude down through the full height
cut = (
    main
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cut_center_x, cut_center_y)
    .rect(cut_length, cut_width)
    .cutBlind(-main_height - 0.002)  # extra to ensure full cut
)

# Rotate the part by -90 deg around X (so Z becomes Y)
cut_rot = cut.rotate((0,0,0), (1,0,0), -90)

# Center the part in 3D space (origin at center of bounding box)
bb = cut_rot.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
final = cut_rot.translate((-center_x, -center_y, -center_z))

final.val().exportStl("MCTS_with_CoT.stl")