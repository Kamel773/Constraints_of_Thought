import cadquery as cq
# Dimensions
rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
# Calculate points for the pentagonal profile
rect_half_len = rect_length / 2
tri_half_base = tri_base / 2
# Rectangle lower left
p1 = (-rect_half_len, 0)
# Rectangle upper left
p2 = (-rect_half_len, rect_height)
# Top triangle left base (centered on rectangle's top edge)
p3 = (-tri_half_base, rect_height)
# Triangle apex (centered above base)
p4 = (0, rect_height + (tri_base / 2))
# Top triangle right base
p5 = (tri_half_base, rect_height)
# Rectangle upper right
p6 = (rect_half_len, rect_height)
# Rectangle lower right
p7 = (rect_half_len, 0)
# Sequence: lower left, upper left, triangle left base, apex, triangle right base, upper right, lower right, close
pent_points = [p1, p2, p3, p4, p5, p6, p7, p1]
profile = cq.Workplane("XY").polyline(pent_points).close()
result = profile.extrude(prism_width)
result.val().exportStl("MCTS_with_CoT.stl")