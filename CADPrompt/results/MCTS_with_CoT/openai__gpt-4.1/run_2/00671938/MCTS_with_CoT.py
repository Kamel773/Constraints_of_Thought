import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(radius)
    .moveTo(*center2)
    .circle(radius)
)
solid = sketch.extrude(height)
zmin = 0
zmax = height
def is_middle_edge(edge):
    verts = [v.toTuple() for v in edge.Vertices()]
    zs = [v[2] for v in verts]
    return not (all(abs(z - zmin) < 1e-7 for z in zs) or all(abs(z - zmax) < 1e-7 for z in zs))
middle_edge_list = [e for e in solid.val().Edges() if is_middle_edge(e)]
if middle_edge_list:
    solid = solid.edges().filter(lambda e: e in middle_edge_list).fillet(0.04)
solid.val().exportStl("MCTS_with_CoT.stl")