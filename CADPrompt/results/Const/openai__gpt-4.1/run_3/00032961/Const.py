import cadquery as cq

# Parameters
total_length = 1.49973
width = 0.16071
thickness = 0.05357
end_radius = width / 2  # 0.080355
hole_diameter = 0.080357

# 2D Profile -- Centered at origin
# The rectangle body (without the semicircular ends)
rect_length = total_length - 2 * end_radius
rect_width = width

# Start a workplane centered at origin in XY
wp = cq.Workplane("XY")

# Draw rectangle in the center and fuse the semicircular ends
profile = (
    wp.rect(rect_length, rect_width)
    .extrude(thickness)
)

# Add left semicircular end
solid = profile.union(
    cq.Workplane("XY")
      .center(-rect_length/2, 0)
      .circle(end_radius)
      .extrude(thickness)
)
# Add right semicircular end
solid = solid.union(
    cq.Workplane("XY")
      .center(rect_length/2, 0)
      .circle(end_radius)
      .extrude(thickness)
)

# Hole positions (centers of the semicircular ends)
hole_offset = (rect_length / 2)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Drill the holes
result = solid.faces("<Z").workplane().pushPoints(hole_centers).hole(hole_diameter)

# Export
result.val().exportStl("Const.stl")