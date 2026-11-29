import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.004
wp = cq.Workplane('XY').rect(length, width)
solid = wp.extrude(height)
def is_parallel_to_x(e, tol=1e-6):
    dir_vec = cq.Vector(e.tangentAt(0.5))
    x_vec = cq.Vector(1,0,0)
    return abs(dir_vec.normalized().dot(x_vec.normalized())) > 1 - tol
edges_to_fillet = solid.edges('|Z').vals()
long_edges = [e for e in edges_to_fillet if is_parallel_to_x(e)]
if long_edges:
    result = solid.edges(long_edges).fillet(fillet_radius)
else:
    result = solid
result.val().exportStl("MCTS_with_CoT.stl")