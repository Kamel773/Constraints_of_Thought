import cadquery as cq

# Parameters
length = 1.5        # X axis
width = 0.016304    # Y axis
height = 1.22283    # Z axis
hole_diameter = 0.130435
hole_spacing = 0.195652
hole1_center_x = 0.433378
num_holes = 3

# Calculate Y and Z positions for the holes
hole_center_y = width / 2  # Centered through width (Y)

# Compute Z positions so all holes fit within height
max_start_z = height - (num_holes - 1) * hole_spacing
hole1_center_z = 0  # Start at the base
if hole1_center_z < 0:
    hole1_center_z = 0
if hole1_center_z > max_start_z:
    hole1_center_z = max_start_z

hole_centers_z = [hole1_center_z + i * hole_spacing for i in range(num_holes)]

# Create the main solid
result = cq.Workplane("XY").box(length, width, height, centered=(False, False, False))

# Cut holes
for zc in hole_centers_z:
    # Select the face on the YZ plane at the desired Z position (X=0 face)
    # We'll use '>X' to select the face at X=0 (since box is not centered)
    result = (
        result.faces('>X')
              .workplane(centerOption='CenterOfBoundBox')
              .center(0, hole_center_y - width / 2)  # Since workplane's origin is at the face center, adjust Y
              .transformed(offset=(hole1_center_x, 0, zc))
              .hole(hole_diameter, depth=width)
    )

# Export to STL
result.val().exportStl("Const.stl")