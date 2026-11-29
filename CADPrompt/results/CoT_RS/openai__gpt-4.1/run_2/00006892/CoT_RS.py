import cadquery as cq

# Dimensions
total_length = 1.5
width = 0.52105
height = 0.15789

# Semi-circle parameters
extra_offset = 0.067116
semi_diameter = (total_length / 2) + 2 * extra_offset  # 1.701232
semi_radius = semi_diameter / 2

# Create the base rectangular prism
box = cq.Workplane("XY").box(total_length, width, height)

# Position for the semi-circle cut:
# - The semi-circle will be centered along the width
# - It will be aligned with the center of one of the long faces (length x height)
# Let's pick the face at Y = -width/2 (one of the longer sides)

# Draw the semi-circle profile on a plane offset from the center by -width/2
semi_circle_profile = (
    cq.Workplane("YZ")
    .transformed(offset=(total_length/2, -width/2, 0))
    .center(-total_length/2, 0)
    .moveTo(0, 0)
    .radiusArc((semi_diameter, 0), semi_radius)
    .lineTo(semi_diameter, -height)
    .lineTo(0, -height)
    .close()
)

# Cut the semi-circular extrusion through the box
result = box.cut(
    semi_circle_profile.extrude(width)
)

# Export the result
result.val().exportStl("CoT_RS.stl")
