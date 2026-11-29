import cadquery as cq

# Dimensions
base_length = 0.75        # X (side profile length of base)
base_height = 0.284211    # Y (height of base)
step_length = 0.347368    # X (side profile length of 2nd step)
step_height = 0.135789    # Y (height of 2nd step)
width = 0.658737          # Z (extrusion direction, width of both steps)

# Construct the stepped side profile as a closed polyline
# Starting from the bottom left, go clockwise:
# 1. (0, 0) (bottom left of base)
# 2. (base_length, 0) (bottom right of base)
# 3. (base_length, base_height) (top right of base)
# 4. (step_length, base_height) (bottom right of 2nd step)
# 5. (step_length, base_height + step_height) (top right of 2nd step)
# 6. (0, base_height + step_height) (top left of 2nd step)
# 7. (0, 0) (close the profile)

profile_points = [
    (0, 0),
    (base_length, 0),
    (base_length, base_height),
    (step_length, base_height),
    (step_length, base_height + step_height),
    (0, base_height + step_height),
    (0, 0)
]

result = (
    cq.Workplane("XZ")
    .polyline(profile_points)
    .close()
    .extrude(width)
)

# Export the solid
result.val().exportStl("Const.stl")