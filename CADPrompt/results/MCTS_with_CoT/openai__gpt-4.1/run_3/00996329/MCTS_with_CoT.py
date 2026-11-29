import cadquery as cq

width = 0.333333
height = 0.083333
length = 0.75 - height
thickness = 0.083333
fillet_radius = 0.01

l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(width, 0)
    .lineTo(width, height)
    .lineTo(height, height)
    .lineTo(height, length)
    .lineTo(0, length)
    .close()
)

bracket = l_shape.extrude(thickness)

external_edges = bracket.edges("|Z and (<<Y or <<X)")

internal_corner_point = cq.Vector(height, height, 0)
def is_vertex_close_to_point(v, p, tol=1e-6):
    v_pt = cq.Vector(*v.toTuple())
    return v_pt == p or v_pt.sub(p).Length <= tol

def edge_has_vertex_at_point(e, p, tol=1e-6):
    return any(is_vertex_close_to_point(v, p, tol) for v in e.Vertices())

internal_edges = bracket.edges().filter(lambda e: edge_has_vertex_at_point(e, internal_corner_point))

bracket = (
    bracket
    .edges("|Z and (<<Y or <<X)").fillet(fillet_radius)
    .edges(lambda e: edge_has_vertex_at_point(e, internal_corner_point)).fillet(fillet_radius)
)

bracket.val().exportStl("MCTS_with_CoT.stl")