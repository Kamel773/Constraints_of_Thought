import cadquery as cq
import math

# Parameters
base_length = 1.19143
triangle_height = 0.85714
extrude_height = 0.085714
fillet_radius = 0.094286
fillet_outer_diameter = 0.214604
hole_diameter = 0.094286

# Triangle base points
p1 = (-base_length / 2, 0)
p2 = ( base_length / 2, 0)
p3 = (0, triangle_height)

# Amount to trim off the top (flat edge)
flat_offset = 0.03  # This gives a small flat edge

trim_y = triangle_height - flat_offset
# The x-extent of the flat: find intersection with triangle sides
side_slope = triangle_height / (base_length / 2)
x_flat = flat_offset / side_slope  # x-distance from center where the cut meets sides
flat_p1 = (-x_flat, trim_y)
flat_p2 = ( x_flat, trim_y)

# 2D Sketch: triangle w/ flat top
sketch = (
    cq.Workplane("XY")
    .moveTo(*p1)
    .lineTo(*p2)
    .lineTo(*flat_p2)
    .lineTo(*flat_p1)
    .close()
)

# At this point, sketch is a 2D wire. Use objectsToCut() to get the wire before applying fillet
def get_wire(obj):
    wires = obj.ctx.pendingWires if hasattr(obj.ctx, 'pendingWires') else []
    if len(wires) == 1:
        return obj
    else:
        raise ValueError("Could not extract planar wire for fillet operation.")

# Fillet bottom corners (inner radius)
sketch = sketch.fillet(fillet_radius)

# The outer diameter is greater than twice the fillet radius, but with fillet() we set the radius. Apply a second, larger fillet if possible.
outer_radius = fillet_outer_diameter / 2
if outer_radius > fillet_radius:
    sketch = sketch.fillet(outer_radius)

# Hole positions: near each corner
hole_offset = 0.13  # Distance from each vertex along each edge

def point_along(p_from, p_to, offset):
    dx = p_to[0] - p_from[0]
    dy = p_to[1] - p_from[1]
    length = math.hypot(dx, dy)
    return (p_from[0] + dx * offset / length, p_from[1] + dy * offset / length)

# Place holes near p1, p2, flat_p1 (left base, right base, left of top flat), flat_p2 (right of top flat)
# Because the top is flat, let's put holes at the two base corners and one near the center of the flat
corner_holes = [
    point_along(p1, p2, hole_offset),  # near left base
    point_along(p2, p1, hole_offset),  # near right base
    ((flat_p1[0] + flat_p2[0]) / 2, trim_y - hole_offset),  # centered near flat top, offset down
]

# Extrude to thickness (must be planar face, not just wire)
tri = sketch.close().consolidateWires().face().extrude(extrude_height)

# Now cut holes at the hole positions
tri = tri.faces(">Z").workplane(centerOption='CenterOfMass').pushPoints(corner_holes).hole(hole_diameter)

# Cut a rectangular section from the flat top edge
rect_cut_width = 0.3  # width of rectangle to cut
rect_cut_height = 0.07  # height of rectangle to cut
rect_cut_depth = extrude_height * 1.2
rect_cut_center_y = trim_y - rect_cut_height/2

tri = tri.cut(
    cq.Workplane("XY")
    .center(0, rect_cut_center_y)
    .rect(rect_cut_width, rect_cut_height)
    .extrude(rect_cut_depth)
)

# Cylindrical hole near the base center
base_center_x = 0
base_center_y = 0 + hole_offset  # slightly above the base edge
tri = tri.faces("<Z").workplane(centerOption='CenterOfMass').pushPoints([(base_center_x, base_center_y)]).hole(hole_diameter * 1.2)

# Export to STL
tri.val().exportStl("MCTS.stl")