import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0015
result = cq.Workplane("XY").box(length, width, height)
vertical_edges = result.edges("|Z")
vertical_edges_list = vertical_edges.vals()
edges_long = []
tol = 1e-6
for e in vertical_edges_list:
    center = e.Center()
    if abs(center.y) > (width/2 - tol):
        edges_long.append(e)
if fillet_radius * 2 > width:
    raise ValueError(f"Fillet radius {fillet_radius} too large for width {width}")
if edges_long:
    # Correct edge selection using CQ's .edges() method with the objects parameter
    result = result.edges(edges_long).fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")