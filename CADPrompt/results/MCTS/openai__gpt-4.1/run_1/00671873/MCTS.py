import cadquery as cq

# Dimensions
base_length = 0.75
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
profile_width = 0.658737

# Create the 2D side profile as a polyline
# Start at the bottom-left corner (0,0), y is height, x is length
profile_points = [
    (0, 0),  # Bottom left of base
    (base_length, 0),  # Bottom right of base
    (base_length, base_height),  # Top right of base
    (base_length - step_length, base_height),  # Step corner (bottom left of step)
    (base_length - step_length, base_height + step_height),  # Top left of step
    (base_length, base_height + step_height),  # Top right of step
    (base_length, 0),  # Down to bottom right of base
    (0, 0)  # Close shape
]

# Remove redundant last point for wire
profile_points = profile_points[:-1]

# Create the 2D profile wire
side_profile = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
)

# Extrude the profile to create the 3D pedestal
pedestal = side_profile.extrude(profile_width)

# Export the result as STL
pedestal.val().exportStl("MCTS.stl")