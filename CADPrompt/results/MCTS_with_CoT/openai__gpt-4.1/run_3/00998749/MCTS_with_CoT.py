import cadquery as cq

base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_outer_width = base_width
wall_outer_height = base_height
wall_inner_width = 0.382387
wall_inner_height = 0.721321
wall_thickness_x = (wall_outer_width - wall_inner_width) / 2
wall_thickness_y = (wall_outer_height - wall_inner_height) / 2
wall_height = 0.131228
fillet_radius = 0.017381

base = cq.Workplane("XY").rect(base_width, base_height).extrude(base_depth)

wall_profile = (
    base.faces("+Z")
    .workplane()
    .rect(wall_outer_width, wall_outer_height)
    .rect(wall_inner_width, wall_inner_height, forConstruction=False)
)

walls = wall_profile.extrude(wall_height)

# Helper to find inside vertical edges on the wall ring

def is_inner_vertical_edge(edge):
    v1, v2 = edge.startPoint(), edge.endPoint()
    zs = [v1.z, v2.z]
    if min(zs) < 0 or max(zs) > wall_height:
        return False
    xs = [v1.x, v2.x]
    ys = [v1.y, v2.y]
    tol = 1e-5
    x_ok = all(abs(abs(x) - wall_inner_width/2) < tol for x in xs)
    y_ok = all(abs(abs(y) - wall_inner_height/2) < tol for y in ys)
    if (x_ok and not y_ok) or (y_ok and not x_ok):
        return True
    return False

inner_edges = [e for e in walls.edges() if is_inner_vertical_edge(e)]
if inner_edges:
    walls = walls.edges(inner_edges).fillet(fillet_radius)

box = base.union(walls)

length = base_width
width = base_height
height = base_depth + wall_height
translate_x = length/2 - 0.030417
translate_y = width/2 - 0.030417 + 0.001564
translate_z = height/2
box = box.translate((translate_x, translate_y, translate_z))

box.val().exportStl("MCTS_with_CoT.stl")