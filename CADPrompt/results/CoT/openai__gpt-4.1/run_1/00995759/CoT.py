import cadquery as cq

# Define dimensions
length = 0.75      # X direction (long side)
width = 0.5        # Y direction (short side)
height = 0.375     # Z direction (thickness)
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# 1. Create the rectangular base
rect = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# 2. Sketch the semi-circle on the front face (one of the long sides, say negative Y face)
# The semi-circle's flat side must be flush with the rectangle face
# Center the semi-circle horizontally on the long edge
semi_circle_center_x = 0  # Centered in X
semi_circle_center_y = -width/2  # On the -Y face
semi_circle_center_z = semi_radius  # Place center so flat edge aligns with bottom of rectangle

# 3. Create the cutout
semi_cut = (
    rect.faces('>Y')                # Select the positive Y face (long side, you can use <Y for negative)
    .workplane(centerOption='CenterOfBoundBox')
    .center(0, 0)                   # Center along X
    .moveTo(0, -height/2 + semi_radius)  # Place the semi-circle so its flat edge is at the face
    .radiusArc((semi_radius, 0), -semi_radius)
    .lineTo(-semi_radius, 0)
    .close()
    .cutBlind(-semi_radius*2)       # Cut deep enough to go through
)

# Export as STL
semi_cut.val().exportStl("CoT.stl")