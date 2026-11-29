import cadquery as cq

# Dimensions
total_length = 0.75
width = 0.5
step_height = 0.25
extrude_depth = 0.25

# Calculate step lengths
step1_length = total_length
step2_length = total_length - 0.25
step3_length = total_length - 0.25*2

# Start at bottom-left corner
overlay = []
# Bottom edge of base step
overlay.append((0, 0))
overlay.append((step1_length, 0))
# Up to top of base step
overlay.append((step1_length, step_height))
# Over to end of second step
overlay.append((step2_length, step_height))
# Up to top of second step
overlay.append((step2_length, step_height*2))
# Over to end of third step
overlay.append((step3_length, step_height*2))
# Up to top of third step
overlay.append((step3_length, step_height*3))
# Back to origin in y
overlay.append((0, step_height*3))
# Down to bottom left
overlay.append((0, 0))

# Create 2D profile
profile = cq.Workplane("XY").polyline(overlay).close()
# Extrude in Y (width direction)
pedestal = profile.extrude(width)
# Translate as required
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export as STL
pedestal.val().exportStl("CoT.stl")
