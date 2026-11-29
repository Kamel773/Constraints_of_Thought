import cadquery as cq
# Dimensions
rect_w = 1.30586
rect_h = 0.616516
tri_total_h = 1.25576
tri_h = tri_total_h - rect_h  # Height of the triangle on top
cut_tri_base = 0.019678
cut_tri_h = 0.101205
thickness = 0.023051
# Base rectangle lower-left corner at (0, 0)
p0 = (0, 0)
p1 = (rect_w, 0)
p2 = (rect_w, rect_h)
p3 = (0, rect_h)
# Triangle on top
tri_top_center = (rect_w / 2, rect_h + tri_h)
# Cut triangle (bottom left)
cut_bl_1 = (0, 0)
cut_bl_2 = (cut_tri_base, 0)
cut_bl_3 = (0, cut_tri_h)
# Cut triangle (bottom right)
cut_br_1 = (rect_w, 0)
cut_br_2 = (rect_w - cut_tri_base, 0)
cut_br_3 = (rect_w, cut_tri_h)
# Construct the profile
pts = []
# Start at (cut_tri_base, 0)
pts.append((cut_tri_base, 0))
# Move to (rect_w - cut_tri_base, 0)
pts.append((rect_w - cut_tri_base, 0))
# Up to (rect_w, cut_tri_h)
pts.append((rect_w, cut_tri_h))
# Up to (rect_w, rect_h)
pts.append((rect_w, rect_h))
# Up to triangle apex
pts.append(tri_top_center)
# Down to (0, rect_h)
pts.append((0, rect_h))
# Down to (0, cut_tri_h)
pts.append((0, cut_tri_h))
# Close to starting point
# Build the wire
wp = cq.Workplane("XY").polyline(pts).close()
# Extrude
result = wp.extrude(thickness)
# Rotate -90 deg around Z
result = result.rotate((0,0,0), (0,0,1), -90)
# Center point of base before translation (find geometric center in XY)
x_c = rect_h / 2 + tri_h / 2  # Actually, original center is at (rect_w/2, (tri_total_h/2))
y_c = tri_total_h / 2
# But we are told to place center at (0.605354, -0.75, 0)
# Find current center in XY
import numpy as np
# Approximate as centroid of polygon
poly_pts = pts
cx = sum([p[0] for p in poly_pts]) / len(poly_pts)
cy = sum([p[1] for p in poly_pts]) / len(poly_pts)
# Since we rotated -90 deg, swap and sign
cxr = -cy
cyr = cx
tx = 0.605354 - cxr
ty = -0.75 - cyr
result = result.translate((tx, ty, 0))
result.val().exportStl("MCTS_with_Const.stl")