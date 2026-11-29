import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.5
step_height = 0.25
step_reduction = 0.25  # Each step reduces by 0.25 units in length
num_steps = 3
extrude_depth = 0.25

# Calculate lengths for each step
lengths = [base_length - i * step_reduction for i in range(num_steps)]
width = base_width

# Heights of each rectangle (stacked)
heights = [step_height * i for i in range(num_steps)]

# Build the points for the closed profile (start at bottom left)
points = []
# Start at bottom left of base
points.append(( -base_length/2, 0 ))
# Bottom right of base
points.append(( base_length/2, 0 ))
# Top right of base
points.append(( base_length/2, step_height ))

# Second step
second_length = base_length - step_reduction
second_left = -second_length/2
second_right = second_length/2
# Right edge up to second step
points.append(( second_right, step_height ))
# Top right of second step
points.append(( second_right, step_height*2 ))

# Third step
third_length = base_length - 2*step_reduction
third_left = -third_length/2
third_right = third_length/2
# Right edge up to third step
points.append(( third_right, step_height*2 ))
# Top right of third step
points.append(( third_right, step_height*3 ))
# Top left of third step
points.append(( third_left, step_height*3 ))
# Down left edge of third step
points.append(( third_left, step_height*2 ))
# Down left edge of second step
points.append(( second_left, step_height*2 ))
# Down left edge of base
points.append(( second_left, step_height ))
# Back to start
points.append(( -base_length/2, step_height ))
# Close shape
points.append(( -base_length/2, 0 ))

# Create the 2D profile
profile = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
)

# Extrude the profile to create 3D shape
pedestal = profile.extrude(width)

# Center the extrusion in Y (width direction)
pedestal = pedestal.translate((0, -width/2, 0))

# Move the 3D pedestal to the specified position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export the result as STL
pedestal.val().exportStl("MCTS.stl")