import cadquery as cq

# Parameters
total_length = 1.48234  # X
total_width = 0.413495   # Y
total_height = 0.039009 # Z

# Right cutout
gap_right = 0.115044
right_cutout_length = 0.147465  # X (along length)
right_cutout_width = 0.183609   # Y (along width)

# Left cutout
gap_left = 0.101171
left_cutout_length = 0.320737    # X (along length)
left_cutout_width = 0.187173     # Y (along width)

# Create base rectangle (centered on XY)
base = (
    cq.Workplane('XY')
    .rect(total_length, total_width)
    .extrude(total_height)
)

# Calculate X positions for cutouts (relative to center)
# For right cutout:
# Center of right cutout is at:
# x = (total_length/2) - gap_right - (right_cutout_length / 2)
right_cutout_x = (total_length / 2) - gap_right - (right_cutout_length / 2)
right_cutout_y = 0  # Centered in Y

# For left cutout:
# Center of left cutout is at:
# x = -(total_length/2) + gap_left + (left_cutout_length / 2)
left_cutout_x = -(total_length / 2) + gap_left + (left_cutout_length / 2)
left_cutout_y = 0  # Centered in Y

# Make cutouts
result = (
    base
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(right_cutout_x, right_cutout_y), (left_cutout_x, left_cutout_y)])
    .rect(right_cutout_length, right_cutout_width)
    .rect(left_cutout_length, left_cutout_width)
    .cutBlind(-total_height)
)

# The above creates two cutouts by stacking two rectangles at the two points, but CadQuery would interpret this as a single compound rectangle.
# Instead, cut them separately for clarity:

# Cut right cutout
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(right_cutout_x, right_cutout_y).rect(right_cutout_length, right_cutout_width).cutBlind(-total_height)

# Cut left cutout
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(left_cutout_x, left_cutout_y).rect(left_cutout_length, left_cutout_width).cutBlind(-total_height)

# Translate in X by 0.008832 units and in Z by half the height to center vertically
result = result.translate((0.008832, 0, total_height/2))

# Export as STL
result.val().exportStl("CoT_RS.stl")