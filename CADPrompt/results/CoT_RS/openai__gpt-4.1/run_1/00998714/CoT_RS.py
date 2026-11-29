import cadquery as cq
import math

# Triangle parameters
side = 0.929516
height = math.sqrt(side**2 - (side/2)**2)  # Height of equilateral triangle

diameter = 2/3 * side  # 0.619677
radius = diameter / 2

# Points for a downward equilateral triangle centered at (0,0)
p1 = (-side/2, height/3)           # left base
p2 = (side/2, height/3)            # right base
p3 = (0, -2*height/3)              # bottom apex

# Center of semicircle is at bottom apex
semicircle_center = p3

# First, create the triangle as a 2D face
triangle = (
    cq.Workplane("XY")
      .polyline([p1, p2, p3])
      .close()
      .consolidateWires() # not strictly needed, but good practice
      .toPending()
)

# Extrude triangle BEFORE cutting (cut expects a solid as base)
triangle3d = triangle.extrude(0.3)

# Make the semicircular cutter (semicircle only)
# Start with a full circle, extrude it, then intersect with a rectangle to get a semicircle
semicircle_cutter = (
    cq.Workplane("XY")
      .center(semicircle_center[0], semicircle_center[1])
      .circle(radius)
      .extrude(0.01)
      .translate((0,0,-0.005))
      .intersect(
          cq.Workplane("XY")
              .center(semicircle_center[0], semicircle_center[1])
              .rect(diameter, diameter/2)
              .extrude(0.02)
              .translate((0,0,-0.01))
      )
)

# Now perform cut
result = triangle3d.cut(semicircle_cutter)

# Export STL
result.val().exportStl("CoT_RS.stl")
