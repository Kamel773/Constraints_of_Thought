import cadquery as cq
import math

# Parameters
theta1 = math.radians(20)      # sector angle (minor sector)
theta2 = math.radians(18)      # slightly smaller for the inner cut
radius_outer = 0.18
radius_inner = 0.18 - 0.0015   # marginally smaller

# Path for extrusion: rectangle on XY, centered at (-0.00375, 0)
rect_width = 0.0075
rect_height = 0.750037
rect_center = (-0.00375, 0)

# 1. Make outer sector in XZ plane, centered at (0,0,0)
outer_sector = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .radiusArc((radius_outer * math.sin(theta1), radius_outer * math.cos(theta1)), radius_outer)
    .lineTo(0, 0)
    .close()
)

# 2. Make path: rectangle on XY, centered at (-0.00375,0)
path = (
    cq.Workplane("XY")
    .center(rect_center[0], rect_center[1])
    .rect(rect_width, rect_height, forConstruction=False)
    .edges("|Y")
    .val()
)

# For sweep, use the centerline (left edge of rectangle for path)
# But to make a shell, we sweep the sector along the rectangle profile
# Since sweep along a profile (rectangle) is not direct in CadQuery, we can extrude and then cut.

# Alternatively, extrude the sector along the rectangle height
outer = (
    outer_sector
    .workplane(offset=0)
    .center(rect_center[0], rect_center[1] - rect_height/2)
    .extrude(rect_height, both=False)
)

# 3. Make inner (cutting) sector, same center, slightly smaller radius
inner_sector = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .radiusArc((radius_inner * math.sin(theta2), radius_inner * math.cos(theta2)), radius_inner)
    .lineTo(0, 0)
    .close()
)

# 4. Extrude inner sector along the same path, for cut
inner = (
    inner_sector
    .workplane(offset=0)
    .center(rect_center[0], rect_center[1] - rect_height/2)
    .extrude(rect_height + 0.01, both=False)
)

# 5. Cut the inner from the outer
hollow_sector = outer.cut(inner)

# 6. Final position: translate and rotate
final_obj = hollow_sector.translate((0.180047, -0.375015, 0)).rotate((0,0,0), (0,0,1), 180)

# 7. Export
final_obj.val().exportStl("CoT_RS.stl")
