import cadquery as cq
import math

# Parameters
theta = math.radians(40)  # Minor sector angle (e.g., 40 degrees)
r_outer = 0.18
r_inner = 0.18 - 0.003  # Slightly smaller radius for hollowing (e.g., 0.003 units thinner)

# Rectangle path dimensions and placement
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# Step 1: Sketch the minor sector (on XZ plane)
def sector_wire(radius, angle):
    # Start point on arc (angle 0)
    p1 = (radius, 0)
    # End point on arc (angle theta)
    p2 = (
        radius * math.cos(angle),
        radius * math.sin(angle)
    )
    # Center
    p0 = (0, 0)
    # Build sector as: center -> p1 -> arc to p2 -> line to center -> close
    return (
        cq.Workplane("XZ")
        .moveTo(*p0)
        .lineTo(*p1)
        .threePointArc(p2, (0, 0))  # Arc from p1 to p2 passing through an intermediate (0,0) would be degenerate.
        .lineTo(*p0)
        .close()
    )

# Correct threePointArc usage: For a sector, arc should go from p1 to p2 passing through correct midpoint.
# But midpoint can't be (0,0). Instead, use a midpoint between p1 and p2, but slightly offset from the chord.
def sector_wire(radius, angle):
    # Start point on arc (angle 0)
    p1 = (radius, 0)
    # End point on arc (angle theta)
    p2 = (
        radius * math.cos(angle),
        radius * math.sin(angle)
    )
    # Midpoint on the arc (at half the angle)
    mid_angle = angle / 2
    pm = (
        radius * math.cos(mid_angle),
        radius * math.sin(mid_angle)
    )
    p0 = (0, 0)
    return (
        cq.Workplane("XZ")
        .moveTo(*p0)
        .lineTo(*p1)
        .threePointArc(pm, p2)
        .lineTo(*p0)
        .close()
    )

# Create sector profile
sector_profile = sector_wire(r_outer, theta)

# Step 2: Extrude along a rectangle path
# Define rectangle path on XY (centered at (-0.00375, 0))
rect_path = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_length, centered=True)
)

# For sweep, create a path as a wire
rect_wire = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_length, centered=True)
    .wire()
)

# Sweep sector along the rectangular path
gross_solid = sector_profile.sweep(rect_wire.val(), isFrenet=True)

# Step 3: Sketch inner sector (same center, slightly smaller radius) and cut
sector_inner_profile = sector_wire(r_inner, theta)

# Sweep inner sector along same path (for cutting)
inner_solid = sector_inner_profile.sweep(rect_wire.val(), isFrenet=True)

# Cut inner sector from the gross solid to hollow it out
hollow_sector = gross_solid.cut(inner_solid)

# Step 4: Translate and rotate final object
final_obj = (
    hollow_sector
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 0), (0, 0, 1), 180)
)

# Export as STL
final_obj.val().exportStl("MCTS.stl")