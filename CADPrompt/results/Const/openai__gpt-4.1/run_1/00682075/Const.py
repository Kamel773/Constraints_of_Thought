import cadquery as cq

# Step 1: Define dimensions for each rectangle (step)
base_length = 0.75
step_height = 0.5
step_depth = 0.25

# The three steps: from bottom to top
rect1_length = base_length
rect2_length = base_length - step_depth  # 0.5
rect3_length = base_length - 2 * step_depth  # 0.25

rect_height = step_height  # Each step is 0.5 units tall

# Create the 2D profile for the side view of the pedestal
points = [
    # Bottom left of base
    (0, 0),
    # Bottom right of base
    (rect1_length, 0),
    # Top right of base
    (rect1_length, rect_height),
    # Top right of second step
    (rect2_length, rect_height),
    # Top of first step is also bottom of second step
    (rect2_length, rect_height * 2),
    # Top right of third step
    (rect3_length, rect_height * 2),
    # Top left of third step
    (rect3_length, rect_height * 3),
    # Top left overall
    (0, rect_height * 3),
    # Bottom left overall
    (0, 0)
]

# Build the wire profile
profile = cq.Workplane("XY").polyline(points).close()

# Step 5: Extrude the profile to give it thickness
solid = profile.extrude(step_depth)

# Step 6: Translate the model to the desired position
final_obj = solid.translate((0.375, -0.25, -0.020659))

# Export as STL
final_obj.val().exportStl("Const.stl")