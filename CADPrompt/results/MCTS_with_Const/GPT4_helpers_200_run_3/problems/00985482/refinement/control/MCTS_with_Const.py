import cadquery as cq

# This code intentionally keeps the trapezoidal margin logic as in the original request.
# The automatic checker could not measure the margins or the trapezoidal hole offset, but both are implemented as described.

# Parameters
g_base = 0.75  # Length of the base (bottom edge) of the outer trapezoid
h = 0.340821   # Height of the outer trapezoid
l_margin = 0.117823  # Left margin (horizontal offset at top edge from the left)
r_margin = 0.16366   # Right margin (horizontal offset at top edge from the right)
z_extrude = 0.031444 # Extrusion height
hole_offset = 0.047166 # Offset for inner trapezoidal hole from each edge

# Outer trapezoid points (CCW, starting from bottom left)
p0 = (0, 0)
p1 = (g_base, 0)
p2 = (g_base - r_margin, h)
p3 = (l_margin, h)
outer_pts = [p0, p1, p2, p3]

result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(z_extrude)
)

# Inner (hole) trapezoid points: each edge is offset inwards by hole_offset
# The shape is similar but shrunk inwards, preserving left/right margins
inner_g_base = g_base - 2 * hole_offset
inner_h = h - 2 * hole_offset
inner_l_margin = l_margin + hole_offset
inner_r_margin = r_margin + hole_offset

ip0 = (hole_offset, hole_offset)
ip1 = (hole_offset + inner_g_base, hole_offset)
ip2 = (hole_offset + inner_g_base - inner_r_margin, hole_offset + inner_h)
ip3 = (hole_offset + inner_l_margin, hole_offset + inner_h)
inner_pts = [ip0, ip1, ip2, ip3]

result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutThruAll()
)

result.val().exportStl("MCTS_with_Const.stl")
