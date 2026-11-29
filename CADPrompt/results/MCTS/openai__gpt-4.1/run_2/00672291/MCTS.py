import cadquery as cq

# Dimensions
total_length = 0.75      # Main body length (X direction)
main_height = 0.3        # Main body height (Y direction)
main_width = 0.015       # Thickness (Z direction)
ext_width = 0.15         # Top extension width (X direction)
ext_height = main_width # Top extension height (Y direction)

# The L shape is in the XY plane, with main body along X, extension along Y at the top right
# We'll sketch the profile as a closed polyline

# The profile coordinates (in XY) start at origin (0,0):
# 1. (0, 0) - bottom-left
# 2. (total_length, 0) - bottom-right
# 3. (total_length, main_height) - top-right of main body
# 4. (total_length - ext_width, main_height) - left edge of extension
# 5. (total_length - ext_width, main_height + ext_height) - top-left of extension
# 6. (total_length - ext_width - (total_length - ext_width), main_height + ext_height) = (0, main_height + ext_height) - top-left
# 7. (0, 0) - back to origin

# But the extension is on top at the end of the main body, with width ext_width, and height ext_height
# So the L's vertical is (0,0) to (0, main_height+ext_height), horizontal is (0,0) to (total_length,0), vertical up to (total_length, main_height), left to (total_length - ext_width, main_height), up to (total_length - ext_width, main_height + ext_height), then back to (0, main_height + ext_height)

profile_points = [
    (0, 0),
    (total_length, 0),
    (total_length, main_height),
    (total_length - ext_width, main_height),
    (total_length - ext_width, main_height + ext_height),
    (0, main_height + ext_height),
]

# Build the L-shaped profile
result = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
    .extrude(main_width)
)

# Export as STL
result.val().exportStl("MCTS.stl")