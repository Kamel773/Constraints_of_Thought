import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.5
step_height = 0.25  # Each step is 0.25 units high
step_reduction = 0.25  # Each step reduces length by 0.25 units
extrude_depth = 0.25

# Calculate positions for each step
# We'll draw the profile in the XZ plane and extrude along Y
# Start at origin (0,0)
pts = []
# Bottom step (base)
pts.append((0, 0))  # Bottom left
pts.append((base_length, 0))  # Bottom right
pts.append((base_length, step_height))  # Up to first step
# Second step
pts.append((base_length - step_reduction, step_height))
pts.append((base_length - step_reduction, step_height*2))
# Third step
pts.append((base_length - step_reduction*2, step_height*2))
pts.append((base_length - step_reduction*2, step_height*3))  # Top left
pts.append((0, step_height*3))  # Top left corner
# Back down to bottom left to close
pts.append((0, 0))

# Make the wire/profile
profile = cq.Workplane("XZ").polyline(pts).close()

# Extrude along Y (width direction)
solid = profile.extrude(base_width)

# Move to final position
final = solid.translate((0.375, -0.25, -0.020659))

# Export as STL
final.val().exportStl("CoT.stl")
