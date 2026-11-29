import cadquery as cq

cyl_diameter = 1.27949
cyl_height = 1.27949
pocket_length = 0.787604
pocket_width = 0.506095

def is_edge_straight(edge, tol=1e-5):
    verts = list(edge.Vertices())
    if len(verts) < 2:
        return False
    # Check if all verts except for z are same (i.e., edge only in Z)
    xs = [v.X for v in verts]
    ys = [v.Y for v in verts]
    zs = [v.Z for v in verts]
    is_x_straight = all(abs(xs[0] - x) < tol for x in xs)
    is_y_straight = all(abs(ys[0] - y) < tol for y in ys)
    is_z_straight = all(abs(zs[0] - z) < tol for z in zs)
    # Straight edge should have two vertices and all points should be aligned in a single axis
    return sum([is_x_straight, is_y_straight, is_z_straight]) >= 2

result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(pocket_length, pocket_width).cutThruAll()

bb = result.val().BoundingBox()
tol = 1e-5
def is_top_or_bottom_inner_edge(edge):
    verts = list(edge.Vertices())
    if len(verts) < 2:
        return False
    z_coords = [v.Z for v in verts]
    min_z = min(z_coords)
    max_z = max(z_coords)
    at_top = abs(max_z - bb.zmax) < tol
    at_bottom = abs(min_z - bb.zmin) < tol
    match_length = abs(edge.Length() - pocket_length) < tol or abs(edge.Length() - pocket_width) < tol
    is_straight = is_edge_straight(edge, tol)
    return (at_top or at_bottom) and match_length and is_straight

edges_to_chamfer = [e for e in result.edges() if is_top_or_bottom_inner_edge(e)]
result = result.edges(lambda e: e in edges_to_chamfer).chamfer(0.05)

result.val().exportStl("MCTS_with_CoT.stl")