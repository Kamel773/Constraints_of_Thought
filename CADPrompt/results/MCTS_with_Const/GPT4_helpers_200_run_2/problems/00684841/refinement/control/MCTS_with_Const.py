import cadquery as cq
import math

# Parameters
tol = 1e-6
outer_radius = 0.18
margin = 0.003
inner_radius = outer_radius - margin
sector_angle = 42  # degrees

rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# Helper: sector profile on XZ plane (center at (0,0)), angle from 0 to sector_angle
# Returns a Workplane with a closed wire

def sector_profile(wp, radius):
    theta = math.radians(sector_angle)
    x0, z0 = radius, 0
    x1, z1 = radius * math.cos(theta), radius * math.sin(theta)
    return (
        wp.moveTo(x0, z0)
          .radiusArc((x1, z1), -radius)
          .lineTo(0, 0)
          .close()
    )

# 1. Outer sector profile
outer_profile = sector_profile(cq.Workplane("XZ"), outer_radius)

# 2. Path: rectangle on XY plane, centered at (-0.00375, 0)
# Path should be a wire for sweep
path_rect = (
    cq.Workplane("XY")
      .moveTo(rect_center_x, rect_center_y)
      .rect(rect_width, rect_height, centered=True)
)
path_wire = path_rect.wires().val()

# 3. Sweep outer sector along the rectangular path
outer_solid = outer_profile.sweep(path_wire, isFrenet=True)

# 4. Inner (cutting) sector profile, same center, slightly smaller radius
inner_profile = sector_profile(cq.Workplane("XZ"), inner_radius)

# 5. Sweep inner sector along the same path
inner_solid = inner_profile.sweep(path_wire, isFrenet=True)

# 6. Subtract inner from outer to get hollow sector
hollow = outer_solid.cut(inner_solid)

# 7. Transform: translate then rotate 180 deg about Z
result = hollow.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)

result.val().exportStl("MCTS_with_Const.stl")
