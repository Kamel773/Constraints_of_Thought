import cadquery as cq

# Parameters
length = 0.75      # X direction
width = 0.5        # Y direction
height = 0.375     # Z direction
semicircle_diam = 0.5357
semicircle_radius = semicircle_diam / 2.0

# Step 1 & 2: Create base rectangular prism
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Select a lengthwise face (long face on XZ plane at Y = -width/2)
# We'll use the face whose center is at y = -width/2 (the 'front' face)
face_selector = (
    cq.selectors.NearestToPointSelector((0, -width/2, height/2))
)

# Step 4: On that face, sketch a semi-circle with the flat edge flush to the rectangle's edge
# The flat edge of the semi-circle should be coincident with the bottom edge of the face,
# and the center of the semicircle aligned to the middle of the face (x=0, y=-width/2)

# We'll use the face's local coordinates for the sketch
# The "XZ" plane at Y = -width/2, origin (0, -width/2, height/2)

semicircle_center_z = height/2  # Centered vertically on the face
semicircle_center_x = 0         # Centered horizontally
semicircle_center_y = -width/2  # On the face

# Step 5: Cut the semi-circle into the body (depth >= width)
result = (
    result
    .faces(face_selector)
    .workplane(centerOption="CenterOfBoundBox")
    .center(semicircle_center_x, semicircle_center_z - height/2)  # Center on face (x=0, z=0 in local coords)
    .moveTo(0, semicircle_radius)  # Move to semicircle center, with flat at y=0
    .radiusArc((semicircle_radius, 0), semicircle_radius)  # First arc point CCW
    .radiusArc((-semicircle_radius, 0), semicircle_radius) # Second arc point CCW
    .close()  # Flat edge
    .cutBlind(-width)  # Cut into the body at least depth of width
)

# Export to STL
result.val().exportStl("Const.stl")