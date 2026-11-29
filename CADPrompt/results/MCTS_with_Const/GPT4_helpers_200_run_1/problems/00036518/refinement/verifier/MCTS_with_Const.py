import cadquery as cq
import math

D = 0.375
R = D / 2
H = 0.691189
chord_top = 0.208765

y_top = math.sqrt(R**2 - (chord_top/2)**2)
pt_left = (-(chord_top/2), y_top)
pt_right = ((chord_top/2), y_top)
pt_top = (0, R)
pt_center = (0, 0)

# Define base profile (arc at z=0)
theta = 2 * math.asin((chord_top/2)/R)
angle1 = math.degrees(math.asin((chord_top/2)/R))
arc_start_angle = 90 + angle1
arc_end_angle = 90 - angle1
arc_start = (R * math.cos(math.radians(arc_start_angle)), R * math.sin(math.radians(arc_start_angle)))
arc_end = (R * math.cos(math.radians(arc_end_angle)), R * math.sin(math.radians(arc_end_angle)))

base_wire = (
    cq.Workplane("XY")
    .moveTo(*arc_start)
    .threePointArc(pt_top, arc_end)
    .lineTo(0, 0)
    .close()
)

# Define top profile (chord and corresponding arc at z=H)
top_wire = (
    cq.Workplane("XY")
    .workplane(offset=H)
    .moveTo(pt_left[0], pt_left[1])
    .lineTo(pt_right[0], pt_right[1])
    .radiusArc(pt_top, -R)
    .radiusArc(pt_left, -R)
    .close()
)

# Extract wires for lofting
base_profile = base_wire.ctx.pendingWires[-1]
top_profile = top_wire.ctx.pendingWires[-1]

wedge = (
    cq.Workplane("XY")
    .add(base_profile)
    .add(top_profile)
    .loft(combine=True)
)

overl = 0.5
wedge = wedge.translate((0, 0, -overl)).extrude(H + 2*overl)

cyl = cq.Workplane("XY").circle(R).extrude(H)

result = cyl.cut(wedge)

result.val().exportStl("MCTS_with_Const.stl")
