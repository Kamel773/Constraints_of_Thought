import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789

# Semi-circle params
diam = (length / 2) + 2 * 0.067116  # ≈ 1.701232
radius = diam / 2

# Create the base rectangular prism
prism = cq.Workplane('XY').box(length, width, height)

# Positioning for the semi-circle cut
# We want the semi-circle to cut through the center of one of the longer faces (the 'length' face)
# Let's pick the face at y = -(width/2)

# The arc's center is at (0, -width/2, 0), with the flat side along the length, arc facing into the prism
# We'll draw the semi-circle on a plane at y = -(width/2), centered at x = 0, and extrude through the prism

semi_circle_profile = (
    cq.Workplane('XZ', origin=(0, -width/2, 0))
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .lineTo(radius, -height)
    .lineTo(-radius, -height)
    .close()
)

# Extrude the semi-circle cut through the height of the prism (cutting into the prism)
# The extrusion direction is along the Z axis (height)
prism = prism.cut(semi_circle_profile.extrude(height))

# Export as STL
prism.val().exportStl("ToT.stl")