import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_offset_left = 0.228625
cutout_radius = cutout_diameter / 2
wp = cq.Workplane('XY').rect(length, width).extrude(height)
def is_top_edge(edge):
    v0 = edge.Vertices()[0].toTuple()
    v1 = edge.Vertices()[1].toTuple()
    tol = 1e-5
    y0 = round(v0[1], 5)
    y1 = round(v1[1], 5)
    z0 = round(v0[2], 5)
    z1 = round(v1[2], 5)
    return abs(y0 - width/2) < tol and abs(y1 - width/2) < tol and (abs(z0) < tol or abs(z0 - height) < tol) and (abs(z1) < tol or abs(z1 - height) < tol)
edges_sel = wp.edges(is_top_edge)
wp_fillet = wp
if edges_sel.size() > 0:
    wp_fillet = wp.edges(is_top_edge).fillet(fillet_radius)
hole_x = -length/2 + cutout_offset_left
hole_y = width/2 - fillet_radius
result = wp_fillet.faces('>Z').workplane().center(hole_x, hole_y).hole(cutout_diameter)
result.val().exportStl("MCTS_with_Const.stl")