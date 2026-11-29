import cadquery as cq

# Parameters
circle_diameter = 0.15
circle_height = 0.0375
rect_length = 0.691425
rect_width = 0.093715
rect_height = 0.02625  # rectangle is slightly less high than the cylinder

# Create the base cylinder (bulb of the thermometer)
thermometer = (
    cq.Workplane("XY")
    .circle(circle_diameter / 2)
    .extrude(circle_height)
)

# Calculate rectangle position:
# Place rectangle so that its bottom face sits on top of the cylinder,
# and its left edge is tangent to the top of the circle.
# The rectangle extends away from the cylinder.

# The rectangle should be aligned so its width is centered on the circle's center,
# and its length starts at the edge of the circle.

# The top of the cylinder is at z = circle_height
# The rectangle's bottom should be at z = circle_height
# The x position is shifted by (circle_diameter / 2)

thermometer = (
    thermometer.union(
        cq.Workplane("XY")
        .center(circle_diameter / 2, 0)
        .rect(rect_length, rect_width)
        .extrude(rect_height)
        .translate((0, 0, circle_height))
    )
)

# Rotate the assembly so that the 'stem' points up along the Y axis (optional, for 'proper orientation')
# This rotates the object -90 degrees around the X-axis
thermometer = thermometer.rotate((0,0,0), (1,0,0), -90)

# Export as STL
thermometer.val().exportStl("CoT_RS.stl")
