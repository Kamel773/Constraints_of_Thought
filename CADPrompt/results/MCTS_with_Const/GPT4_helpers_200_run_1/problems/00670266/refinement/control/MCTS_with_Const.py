import cadquery as cq
length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
cutout_diameter = 0.195965
cutout_radius = cutout_diameter / 2
cutout_offset_left = 0.228625
wp = cq.Workplane('XY').rect(length, width)
solid = wp.extrude(height)
def is_long_top_edge(e):
    sp = e.startPoint()
    ep = e.endPoint()
    on_top = abs(sp.z - height) < 1e-6 and abs(ep.z - height) < 1e-6
    x_edge = abs(sp.y - ep.y) < 1e-6 and abs(abs(sp.x-ep.x) - length) < 1e-6
    y_edge = abs(sp.x - ep.x) < 1e-6 and abs(abs(sp.y-ep.y) - width) < 1e-6
    return on_top and (x_edge or y_edge)
top_edges = solid.edges().filter(is_long_top_edge)
if top_edges.size() == 0:
    raise ValueError("No suitable top edges found for filleting.")
# Fillet operation must be applied to the SOLID, passing the edge list
solid = solid.fillet(fillet_radius, top_edges)
hole_x = -length/2 + cutout_offset_left
hole_y = width/2 - fillet_radius
result = solid.faces('>Z').workplane().center(hole_x, hole_y).hole(cutout_diameter)
result.val().exportStl("MCTS_with_Const.stl")