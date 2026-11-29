import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 0.413793
plate_height = 0.031034

# Cutout dimensions
cutout_length = (plate_length - 1.28276) / 2  # = 0.10862
cutout_width = plate_width - 0.31034          # = 0.103453
cutout_fillet = 0.025

# Z position for cuts (top face)
cut_extrude_depth = -plate_height - 0.001  # through all

# Y position so cutouts are centered in Y
cutout_center_y = 0

# X positions for two cutouts (at each end)
cutout_offset_x = (plate_length / 2) - (cutout_length / 2)

# Build the main plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Function to make a rounded-2-corner rectangle profile
def rounded_two_corner_rect(w, h, fillet_radius, flip_x=False):
    # Draw rectangle from lower left
    wp = cq.Workplane("XY")
    # Start at (0,0)
    p1 = (0, 0)
    p2 = (w, 0)
    p3 = (w, h)
    p4 = (0, h)
    # If flip_x, mirror on X axis
    if flip_x:
        pts = [p2, p1, p4, p3]
    else:
        pts = [p1, p2, p3, p4]
    # Build the closed rectangle as a Wire
    wire = wp.polyline(pts + [pts[0]]).close()
    # Use .vertices() with correct string selector syntax: no parentheses or commas, only 'X Y'
    if not flip_x:
        # fillet (0,0) and (w,0)
        wire = wire.vertices("0 0 or {} 0".format(w)).fillet(fillet_radius)
    else:
        # fillet (w,h) and (0,h)
        wire = wire.vertices("{} {} or 0 {}".format(w, h, h)).fillet(fillet_radius)
    return wire

# Left cutout (min X)
left_cutout_profile = (
    rounded_two_corner_rect(cutout_length, cutout_width, cutout_fillet, flip_x=False)
)
left_cutout = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(-cutout_offset_x, cutout_center_y)
    .placeSketch(left_cutout_profile)
    .cutBlind(cut_extrude_depth)
)

# Right cutout (max X)
right_cutout_profile = (
    rounded_two_corner_rect(cutout_length, cutout_width, cutout_fillet, flip_x=True)
)
final = (
    left_cutout
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cutout_offset_x, cutout_center_y)
    .placeSketch(right_cutout_profile)
    .cutBlind(cut_extrude_depth)
)

# Export as STL
final.val().exportStl("MCTS.stl")