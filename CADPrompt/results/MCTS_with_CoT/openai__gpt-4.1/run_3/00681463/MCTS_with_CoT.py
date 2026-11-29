import cadquery as cq
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855
wp = cq.Workplane('XY')
box = wp.rect(length, width).extrude(height)
def is_lengthwise_vertical_edge(edge):
    v = edge.startPoint().sub(edge.endPoint())
    is_vertical = abs(v.x) < 1e-6 and abs(v.y) < 1e-6 and abs(v.z) > 1e-6
    spx = edge.startPoint().x
    return is_vertical and (abs(spx - length/2) < 1e-6 or abs(spx + length/2) < 1e-6)
# Use .filter() instead of passing a function directly to .edges()
result = box.edges().filter(is_lengthwise_vertical_edge).fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")