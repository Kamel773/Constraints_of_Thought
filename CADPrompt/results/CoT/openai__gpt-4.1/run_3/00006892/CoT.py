import cadquery as cq

# Dimensions
total_length = 1.5  # length of prism
width = 0.52105  # width of prism
height = 0.15789  # height of prism

# Semi-circle calculation
# diameter = (length/2) + (2 * 0.067116)
semi_diameter = (total_length / 2) + (2 * 0.067116)  # ~1.701232
semi_radius = semi_diameter / 2

# Create the rectangular prism
prism = cq.Workplane("XY").box(total_length, width, height)

# Cutout: Semi-circle on one long face (the side with length x height)
# We'll place the semi-circle such that its flat edge is flush with the long face,
# and its center is centered along the length and at the mid-height of the prism.

# The semi-circle's center along X is at 0, along Y is at -(width/2), and along Z is at 0
# Draw the semi-circle profile on the YZ plane (workplane 'YZ'), extrude along X
semi_profile = (
    cq.Workplane("YZ")
    .center(0, 0)  # Centered at origin in YZ
    .moveTo(0, 0)
    .radiusArc((semi_radius, 0), semi_radius)
    .threePointArc((semi_radius, 0), (0, 0))  # Flat edge
    .close()
)

# Extrude the semi-circle through the height of the prism (height direction is Z)
# We want the cut to go through the whole prism, so extrude a bit more than height
cutout = semi_profile.extrude(height + 0.01, both=True)

# Position the cutout: move its center to the midpoint of the long edge
# The long edge is at X: [-total_length/2, total_length/2],
# Y: at -(width/2) (i.e., the face at minimum Y),
# Z: centered at 0
cutout = cutout.translate((0, -width/2 - 0.001, 0))  # Small offset to ensure through cut

# Subtract the cutout from the prism
result = prism.cut(cutout)

# Export as STL
result.val().exportStl("CoT.stl")
