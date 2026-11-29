import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

tol = 1e-6

def is_lengthwise_vertical_edge(e):
    center = e.Center()
    at_x_end = abs(center.x - length/2) < tol or abs(center.x + length/2) < tol
    vec = e.tangentAt(0.5)
    vertical = abs(abs(vec.z) - 1.0) < tol
    return at_x_end and vertical

result = cq.Workplane("XY").box(length, width, height)
# Select edges by filter, then fillet on the solid
edges_to_fillet = [e for e in result.edges().vals() if is_lengthwise_vertical_edge(e)]
if edges_to_fillet:
    result = result.fillet(fillet_radius, edges_to_fillet)

result.val().exportStl("MCTS_with_Const.stl")