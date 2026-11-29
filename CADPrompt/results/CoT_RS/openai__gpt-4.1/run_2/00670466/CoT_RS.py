import cadquery as cq

# Triangle parameters
base = 0.150756     # base length
height = 1.5        # height from base to apex
thickness = 0.188445  # extrusion height

# Since the triangle is isosceles with base near 90-degree angles,
# the apex will be very close to the base, almost forming a right angle at each base corner.
# Place base from (-base/2, 0) to (+base/2, 0), apex at (0, height).

triangle_pts = [
    (-base/2, 0),
    (base/2, 0),
    (0, height)
]

result = (
    cq.Workplane("XY")
      .polyline(triangle_pts)
      .close()
      .extrude(thickness)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")