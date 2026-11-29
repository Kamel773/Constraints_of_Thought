import cadquery as cq
import math
base = 1.19143
height = 0.85714
corner_inner_radius = 0.094286
corner_outer_diameter = 0.214604
corner_outer_radius = corner_outer_diameter / 2
hole_diameter = 0.094286
extrude_height = 0.085714
def triangle_points(base, height):
    p1 = (-base/2, 0)
    p2 = (base/2, 0)
    p3 = (0, height)
    return [p1, p2, p3]
pts = triangle_points(base, height)
wp = cq.Workplane("XY")
triangle = wp.polyline(pts).close()
solid = triangle.extrude(extrude_height)
verts = solid.faces("<Z").vertices().vals()
bottom_verts_coords = [v.toTuple() for v in verts if abs(v.toTuple()[1]) < 1e-6]
bottom_edges = []
for coord in bottom_verts_coords:
    for e in solid.edges().vals():
        pts = [v.toTuple() for v in e.Vertices()]
        if any(math.isclose(vert[0], coord[0], abs_tol=1e-7) and math.isclose(vert[1], coord[1], abs_tol=1e-7) for vert in pts):
            bottom_edges.append(e)
if bottom_edges:
    solid = solid.edges().filter(lambda e: e in bottom_edges).fillet(corner_inner_radius)
solid = solid.edges().fillet(corner_outer_radius)
trim_height = height
trim_width = base * 2
trim_depth = extrude_height * 2
trim_y = trim_height - 0.02
trim_box = cq.Workplane("XY").box(trim_width, 0.04, trim_depth).translate((0, trim_y + 0.02, extrude_height/2))
solid = solid.cut(trim_box)
hole_offset = 0.06
hole_locations = [
    (-base/2 + hole_offset, 0 + hole_offset),
    (base/2 - hole_offset, 0 + hole_offset),
    (0, trim_y + 0.02 - hole_offset)
]
for (x, y) in hole_locations:
    solid = solid.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_diameter)
rect_width = 0.25
rect_height = 0.10
rect_x = 0
rect_y = trim_y + 0.02 - rect_height/2
rect = cq.Workplane("XY").rect(rect_width, rect_height).extrude(extrude_height * 2)
rect = rect.translate((rect_x, rect_y, extrude_height/2))
solid = solid.cut(rect)
base_hole_offset_y = 0.10
base_hole_diameter = 0.12
base_hole = cq.Workplane("XY").center(0, base_hole_offset_y).circle(base_hole_diameter/2).extrude(extrude_height * 2)
solid = solid.cut(base_hole)
solid = solid.rotate((0,0,0),(1,0,0),180)
solid = solid.translate((0,0,extrude_height/2))
solid.val().exportStl("MCTS_with_CoT.stl")