import cadquery as cq

# Dimensions
total_length = 0.75  # total outer length before subtracting height
height = 0.083333    # thickness (vertical segment)
width = 0.333333     # width (depth of bracket)
length = total_length - height  # horizontal segment

# Thickness of the bracket arms
arm_thickness = height  # use height as thickness of both arms

# Create the L-shaped profile on the XY plane, then extrude in +Z (width)
L_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(length, 0)
    .lineTo(length, arm_thickness)
    .lineTo(arm_thickness, arm_thickness)
    .lineTo(arm_thickness, total_length)
    .lineTo(0, total_length)
    .close()
)

# Extrude the L shape to make the bracket
bracket = L_profile.extrude(width)

# Export as STL
bracket.val().exportStl("CoT.stl")
