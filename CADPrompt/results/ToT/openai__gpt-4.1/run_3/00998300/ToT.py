import cadquery as cq

# Dimensions (all in meters)
vertical_length = 0.036  # x
vertical_width = 0.0135  # y
vertical_height = 0.9    # z

horizontal_length = 0.24 # x (long axis of bar)
horizontal_width = 0.0135 # y (same as vertical)
horizontal_thickness = 0.036 # z (extrusion direction for the horizontal bar)

# Z coordinate for bottom of horizontal bar: 0.15 m below top of vertical
horizontal_bar_bottom_z = vertical_height - 0.15 - horizontal_thickness

# Create vertical rectangle (extruded)
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# Create horizontal rectangle: center it along the vertical's width, and center along X
# Place horizontal bar so its bottom is at horizontal_bar_bottom_z
horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horizontal_bar_bottom_z)
    .center(0, 0)
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_thickness)
)

# Skew the horizontal bar: apply a transform so it is slightly skewed relative to the vertical
# For example, rotate by 10 degrees around the Y axis
import math
horizontal = horizontal.rotate((0,0,0), (0,1,0), 10)

# Combine
result = vertical.union(horizontal)

# Export as STL
result.val().exportStl("ToT.stl")