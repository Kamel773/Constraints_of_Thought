import cadquery as cq
import numpy as np
rect_width = 1.30586
rect_height = 0.616516
tri_total_height = 1.25576
extrude_height = 0.023051
cut_tri_base = 0.019678
cut_tri_height = 0.101205
tri_height = tri_total_height - rect_height
p0 = (0, 0)
p1 = (rect_width, 0)
p2 = (rect_width, rect_height)
p3 = (rect_width/2, tri_total_height)
p4 = (0, rect_height)
poly = [p0, p1, p2, p3, p4]
wp = cq.Workplane("XY").polyline(poly).close().extrude(extrude_height)
cut_left = [
    (0, 0),
    (cut_tri_base, 0),
    (0, cut_tri_height)
]
cut_right = [
    (rect_width, 0),
    (rect_width - cut_tri_base, 0),
    (rect_width, cut_tri_height)
]
cut_left_solid = cq.Workplane("XY").polyline(cut_left).close().extrude(extrude_height * 2)
cut_right_solid = cq.Workplane("XY").polyline(cut_right).close().extrude(extrude_height * 2)
wp = wp.cut(cut_left_solid).cut(cut_right_solid)
def polygon_centroid(pts):
    pts = np.array(pts)
    x = pts[:,0]
    y = pts[:,1]
    a = 0.5 * np.sum(x[:-1]*y[1:] - x[1:]*y[:-1])
    cx = (1/(6*a))*np.sum((x[:-1]+x[1:])*(x[:-1]*y[1:] - x[1:]*y[:-1]))
    cy = (1/(6*a))*np.sum((y[:-1]+y[1:])*(x[:-1]*y[1:] - x[1:]*y[:-1]))
    return cx, cy
poly_closed = poly + [poly[0]]
cx, cy = polygon_centroid(poly_closed)
rot_cx = -cy
rot_cy = cx
tx = 0.605354 - rot_cx
ty = -0.75 - rot_cy
wp = wp.rotate((0,0,0), (0,0,1), -90)
wp = wp.translate((tx, ty, 0))
wp.val().exportStl("MCTS_with_CoT.stl")