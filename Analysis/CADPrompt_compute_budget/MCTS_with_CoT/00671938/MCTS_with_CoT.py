import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2.0
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)
wp = cq.Workplane("XY")
sketch = wp.moveTo(*center1).circle(radius).moveTo(*center2).circle(radius)
solid = sketch.extrude(height)
# Select only the edges that can be safely filleted: side (vertical) edges
vertical_edges = solid.edges("|Z")
# Only fillet if there are suitable edges
if vertical_edges.size() > 0:
    result = solid.fillet(0.04, vertical_edges)
else:
    result = solid
result.val().exportStl("MCTS_with_CoT.stl")