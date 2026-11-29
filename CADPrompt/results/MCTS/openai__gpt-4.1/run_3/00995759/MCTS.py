import cadquery as cq

# Dimensions
length = 0.75      # X-axis (longer side)
width = 0.5        # Y-axis
height = 0.375     # Z-axis
semi_diam = 0.5357 # Diameter of semi-circular cutout
semi_rad = semi_diam / 2

# 1. Create base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# 2. Semi-circular cutout on one of the longer side faces (-X face)
# The -X face is at x = -length/2, Y in [-width/2, width/2], Z in [0, height]
# Center semi-circle vertically on the face (center at z = height/2)
# The center of the semi-circle will be offset from the -X face by semi_rad
face_center_y = 0  # Centered in Y
face_center_z = height / 2
sketch_center_x = -length/2 + semi_rad  # Center of semi-circle (not directly used below)

# Select the -X face and create the semicircular cutout using slot2D
result = (
    result.faces('<<X')                # Select the -X face
    .workplane(centerOption='CenterOfBoundBox')  # Valid center option
    .center(0, face_center_z - height/2)         # Move up by height/2 in local Y (Z for 3D)
    .slot2D(semi_diam, semi_rad)                 # slot2D: length=diameter, width=radius (creates semicircle)
    .cutThruAll()
)

# Export the result as STL
result.val().exportStl("MCTS.stl")