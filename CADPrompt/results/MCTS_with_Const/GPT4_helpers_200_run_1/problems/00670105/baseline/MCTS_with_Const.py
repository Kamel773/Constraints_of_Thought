import cadquery as cq
# Dimensions
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
# Rectangle lower left at (-(rect_width/2), 0), lower right at (rect_width/2, 0)
# Rectangle upper left at (-(rect_width/2), rect_height), upper right at (rect_width/2, rect_height)
# Triangle base center at y=rect_height, from x=-tri_base/2 to x=tri_base/2
# Triangle apex centered at x=0, above y=rect_height
# For a closed pentagon, need to define the apex height. Choose apex so triangle is isosceles: set an arbitrary but reasonable height, e.g., equal to its base for clarity
tri_height = tri_base  # Isosceles triangle, height = base
apex_y = rect_height + tri_height
# Define pentagon profile points in order
p0 = (-rect_width/2, 0)
p1 = (rect_width/2, 0)
p2 = (rect_width/2, rect_height)
p3 = (tri_base/2, rect_height)
p4 = (0, apex_y)
p5 = (-tri_base/2, rect_height)
p6 = (-rect_width/2, rect_height)
# Sequence: base left, base right, upper right, triangle base right, apex, triangle base left, upper left
pent_points = [p0, p1, p2, p3, p4, p5, p6]
result = cq.Workplane("XY").polyline(pent_points).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")