import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane('XY').rect(length, width).extrude(height)
def is_target_corner(v):
    return abs(round(v.Y - width/2, 7)) < 1e-8 and abs(round(abs(v.X) - length/2, 7)) < 1e-8
# Select edges that start from the vertices matching is_target_corner
target_edges = wp.edges(lambda e: any(is_target_corner(v) for v in e.Vertices()))
wp = target_edges.fillet(fillet_radius)
result = wp
result.val().exportStl("MCTS_with_Const.stl")