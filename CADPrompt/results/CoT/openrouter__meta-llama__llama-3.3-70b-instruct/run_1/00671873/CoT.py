from cadquery import cq

# Define the base level dimensions
base_length = 0.75
base_width = 0.658737
base_height =0.284211

# Define the second step dimensions
step_length = 0.347368
step_width = 0.658737
step_height =0.135789

# Create the base level rectangle
base_rect = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Create the second step rectangle
step_rect = cq.Workplane('XY').rect(step_length, step_width).extrude(step_height)

# Position the second step rectangle on top of the base level rectangle
step_rect = step_rect.translate((base_length / 2 - step_length / 2, 0, base_height))

# Combine the two rectangles into a single compound
profile = base_rect.union(step_rect)

# Save the 3D model as an STL file
profile.val().exportStl("CoT.stl")