import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
box = cq.Workplane("XY").box(length, width, height)

fillet_radius = 0.077855

def is_long_vertical_edge(edge):
    verts = edge.Vertices()
    if len(verts) != 2:
        return False
    v1 = verts[0].toTuple()
    v2 = verts[1].toTuple()
    x1, y1, z1 = v1
    x2, y2, z2 = v2
    if abs(x1 - x2) < 1e-7 and abs(y1 - y2) < 1e-7 and abs(z1 - z2) > 0.99 * height:
        if abs(abs(x1) - length/2) < 1e-7:
            return True
    return False

vertical_long_edges = []
for edge in box.edges().vals():
    if is_long_vertical_edge(edge):
        vertical_long_edges.append(edge)

result = box.edges(vertical_long_edges).fillet(fillet_radius)

result.val().exportStl("MCTS_with_CoT.stl")