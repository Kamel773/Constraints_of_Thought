import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789

# Semi-circle parameters
diameter = (length / 2) + 2 * 0.067116  # approx 1.701232
radius = diameter / 2

# Create the rectangular prism
box = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Positioning: 
# The semi-circle needs to cut through the center of one of the longer faces (the face with dimensions length x height)
# We'll choose the +Y face (since width is the smaller axis), so Y = +width/2

# The semi-circle will be centered along the X axis and at the midpoint of the height
semi_circle_center_x = 0
semi_circle_center_y = width / 2 + 0.01  # a tiny offset outside to ensure a full cut
semi_circle_center_z = height / 2

# Draw the semi-circle profile in the XZ plane (centered along X and Z)
# The arc goes from -radius to +radius along X, with flat edge along the bottom
semi_circle_profile = (
    cq.Workplane("XZ")
    .center(0, semi_circle_center_z)
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .lineTo(radius, -height)
    .lineTo(-radius, -height)
    .close()
)

# Extrude the semi-circle through the width of the box (so it cuts through)
semi_cut = semi_circle_profile.extrude(width + 0.02, both=True)  # +0.02 to ensure cut through

# Cut the semi-circle from the box
result = box.cut(semi_cut)

# Export as STL
result.val().exportStl("CoT.stl")
