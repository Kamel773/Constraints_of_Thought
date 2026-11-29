import cadquery as cq

# Parameters
total_length = 1.5
width = 0.52105
height = 0.15789
extra = 0.067116
semi_diameter = (total_length / 2) + 2 * extra  # 1.701232 units
semi_radius = semi_diameter / 2

# Create the base rectangular prism
prism = cq.Workplane("XY").box(total_length, width, height, centered=(True, True, False))

# The semi-circle will be cut along the LENGTH, on one long face (let's use the +Y face, center)
# The center of the semi-circle must be on the long face's center, at the mid-length and at the face
# For the cut, we'll make a semi-circle profile and extrude through the height

# Semi-circle center position:
# X: 0 (centered along length), Y: width/2 (on the +Y face), Z: height/2 (centered vertically)

semi_center_x = 0
semi_center_y = width / 2 + 0.01  # a tiny offset to ensure clean cut
semi_center_z = height / 2

# Make the semi-circle profile on the YZ plane, at X=0
profile = (
    cq.Workplane("YZ")
      .workplane(offset=semi_center_x)
      .center(semi_center_y, semi_center_z)
      .moveTo(0, 0)
      .threePointArc((semi_radius, semi_radius), (semi_radius * 2, 0))
      .lineTo(0, 0)  # close the shape
      .close()
)
# Extrude through the length of the prism, both directions
cutout = profile.extrude(total_length, both=True)

# Cut the semi-cylinder from the base prism
result = prism.cut(cutout)

# Export as STL
result.val().exportStl("ToT.stl")