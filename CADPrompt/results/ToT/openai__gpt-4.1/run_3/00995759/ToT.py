import cadquery as cq

# Parameters
total_length = 0.75   # X direction (long side)
total_width = 0.5     # Y direction
height = 0.375        # Z direction
semi_diameter = 0.5357  # diameter of semi-circular cutout
semi_radius = semi_diameter / 2

# Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(total_length, total_width)
    .extrude(height)
)

# Position for the semi-circle: on the long (X) side, centered on the Y axis, at the top face
# The semi-circle will be sketched on the +X face (right, when looking from above)

# The face to cut is at X = total_length/2
semi_circle_center_y = 0  # Centered vertically
semi_circle_center_z = height / 2  # Centered on Z (height)

# Sketch the semi-circle on the +X face and cut inwards
cutout = (
    base
    .faces('>X')
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Already centered vertically
    .moveTo(0, 0)  # Start at flat edge
    .radiusArc((0, semi_radius), semi_radius)  # Draw arc from bottom to top
    .radiusArc((0, -semi_radius), semi_radius) # And back to bottom
    .close()
    .cutBlind(-0.1)  # Cut inwards (more than total_length for through cut)
)

# Export as STL
cutout.val().exportStl("ToT.stl")