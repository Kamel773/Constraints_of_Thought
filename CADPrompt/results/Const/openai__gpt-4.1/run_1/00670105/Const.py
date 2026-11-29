import cadquery as cq

# Step 1-3: Define rectangle parameters and position
rect_width = 0.477273
rect_height = 0.2727275
rect_bottom_y = 0.0  # Place bottom of rectangle at y=0
rect_left_x = -rect_width / 2  # Center rectangle at x=0
rect_right_x = rect_width / 2
rect_top_y = rect_bottom_y + rect_height

# Step 4-6: Define triangle parameters and position
tri_base_length = 0.204545
tri_base_center_x = 0.0
tri_base_y = rect_top_y
tri_base_left_x = tri_base_center_x - tri_base_length / 2
tri_base_right_x = tri_base_center_x + tri_base_length / 2
# Choose a sensible apex height for a visually balanced pentagon
tri_height = tri_base_length * 0.85  # This is arbitrary but reasonable
tri_apex_x = tri_base_center_x
tri_apex_y = tri_base_y + tri_height

# Step 7: Create pentagonal profile using a wire
pent_points = [
    (rect_left_x, rect_bottom_y),                   # Lower left corner
    (rect_right_x, rect_bottom_y),                  # Lower right corner
    (rect_right_x, rect_top_y),                     # Upper right rectangle
    (tri_base_right_x, tri_base_y),                 # Right base of triangle
    (tri_apex_x, tri_apex_y),                       # Apex of triangle
    (tri_base_left_x, tri_base_y),                  # Left base of triangle
    (rect_left_x, rect_top_y),                      # Upper left rectangle
    (rect_left_x, rect_bottom_y)                    # Close the loop
]

pent_profile = (
    cq.Workplane("XY")
    .polyline(pent_points)
    .close()
)

# Step 8: Extrude to create pentagonal prism
prism_width = 0.75
pent_prism = pent_profile.extrude(prism_width)

# Save as STL
pent_prism.val().exportStl("Const.stl")