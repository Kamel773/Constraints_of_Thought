import cadquery as cq

# Define dimensions
base_length = 0.75
step_width = 0.5
step_height = 0.25
num_steps = 3

# Calculate step lengths
lengths = [base_length - 0.25*i for i in range(num_steps)]

# Build the side profile by specifying the corner points
points = []
# Start at bottom left
points.append((0, 0))
# Bottom right of base
points.append((lengths[0], 0))
# Top right of base
points.append((lengths[0], step_height))
# Top right of second step
points.append((lengths[1], step_height))
points.append((lengths[1], step_height*2))
# Top right of third step
points.append((lengths[2], step_height*2))
points.append((lengths[2], step_height*3))
# Top left of third step
points.append((0, step_height*3))
# Bottom left (close)
points.append((0, 0))

# Make a wire from the points
profile = cq.Workplane("XY").polyline(points).close()
# Extrude to make 3D
pedestal = profile.extrude(step_width)
# Move to desired position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export
pedestal.val().exportStl("ToT.stl")