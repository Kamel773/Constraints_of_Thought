import cadquery as cq
rect_width = 1.30586
rect_height = 0.616516
triangle_total_height = 1.25576
triangle_height = triangle_total_height - rect_height
cut_triangle_base = 0.019678
cut_triangle_height = 0.101205
extrude_thickness = 0.023051
p0 = (0, 0)
p1 = (rect_width, 0)
p2 = (rect_width, rect_height)
p3 = (0, rect_height)
apex_y = rect_height + triangle_height
apex = (rect_width/2, apex_y)
poly_points = [p0, p1, p2, apex, p3]
town = cq.Workplane('XY').polyline(poly_points).close().consolidateWires().toPending()
town = town.extrude(extrude_thickness)
cut_left = cq.Workplane('XY').polyline([
    (0, 0),
    (cut_triangle_base, 0),
    (0, cut_triangle_height)
]).close().consolidateWires().toPending().extrude(extrude_thickness)
town = town.cut(cut_left)
cut_right = cq.Workplane('XY').polyline([
    (rect_width, 0),
    (rect_width - cut_triangle_base, 0),
    (rect_width, cut_triangle_height)
]).close().consolidateWires().toPending().extrude(extrude_thickness)
town = town.cut(cut_right)
from math import radians
town = town.rotate((0,0,0), (0,0,1), -90)
town = town.translate((0.605354, -0.75, 0))
town.val().exportStl('MCTS_with_CoT.stl')