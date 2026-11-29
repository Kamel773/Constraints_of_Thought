import cadquery as cq

extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

tol = 1e-6

def is_vertical(edge):
    try:
        p1 = edge.startPoint()
        p2 = edge.endPoint()
    except AttributeError:
        verts = list(edge.Vertices())
        p1 = verts[0].toTuple()
        p2 = verts[1].toTuple()
    else:
        p1 = p1.toTuple()
        p2 = p2.toTuple()
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dz = p2[2] - p1[2]
    mag = (dx**2 + dy**2 + dz**2)**0.5
    if mag < tol:
        return False
    return abs(dx) < tol and abs(dy) < tol and abs(abs(dz)/mag - 1) < tol

pts = [
    (0, top_height),
    (-mid_length/2 + mid_shift, 0),
    (-bottom_length/2 + bottom_shift, -bottom_height),
    (bottom_length/2 + bottom_shift, -bottom_height),
    (mid_length/2 + mid_shift, 0)
]

result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_length)
)

all_edges = list(result.edges())
vertical_edges = [e for e in all_edges if is_vertical(e)]

if vertical_edges:
    fillet_sel = [e for e in all_edges if any(e.isSameAs(ve) for ve in vertical_edges)]
    if fillet_sel:
        result = result.edges(lambda edge: any(edge.isSameAs(fe) for fe in fillet_sel)).fillet(0.01)

base_z = 0
base_edges_list = list(result.faces("<Z").edges())

def rounded_tuple(v):
    return tuple(round(coord,7) for coord in v.toTuple())

base_edge_pts = [tuple(sorted([rounded_tuple(v) for v in edge.Vertices()])) for edge in base_edges_list]

bl = (-bottom_length/2 + bottom_shift, -bottom_height, base_z)
br = (bottom_length/2 + bottom_shift, -bottom_height, base_z)
mr = (mid_length/2 + mid_shift, 0, base_z)

def sort_pts(a, b):
    return tuple(sorted([tuple(round(x,7) for x in a), tuple(round(x,7) for x in b)]))

edge_idx_1 = None
edge_idx_2 = None
for i, pts_pair in enumerate(base_edge_pts):
    if sort_pts(bl, br) == pts_pair:
        edge_idx_1 = i
    if sort_pts(br, mr) == pts_pair:
        edge_idx_2 = i

if edge_idx_1 is not None and edge_idx_2 is not None:
    edges_to_chamfer = [base_edges_list[edge_idx_1], base_edges_list[edge_idx_2]]
    chamfer_sel = [e for e in base_edges_list if any(e.isSameAs(ed) for ed in edges_to_chamfer)]
    if chamfer_sel:
        result = result.edges(lambda edge: any(edge.isSameAs(ce) for ce in chamfer_sel)).chamfer(0.008)

result.val().exportStl("MCTS_with_CoT.stl")