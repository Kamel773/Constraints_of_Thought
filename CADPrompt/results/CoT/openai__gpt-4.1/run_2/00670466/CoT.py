import cadquery as cq

# Parameters
base = 0.150756  # Length of base
height = 1.5     # Height from base to apex
extrude_height = 0.188445

# The isosceles triangle has two base angles close to 90°.
# Place base along the X-axis, centered at the origin.
# Base vertices:
#   (-base/2, 0)
#   ( base/2, 0)
# Apex:
#   (0, height)

triangle_points = [
    (-base/2, 0),
    ( base/2, 0),
    (0, height)
]

# Create the triangle sketch and extrude
result = (
    cq.Workplane("XY")
      .polyline(triangle_points)
      .close()
      .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
