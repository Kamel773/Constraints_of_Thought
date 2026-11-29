import cadquery as cq

height = 0.75
radius = 0.419231 / 2
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)

# Draw the two circles as wires and fuse them using union()
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(radius)
    .moveTo(center2[0], center2[1])
    .circle(radius)
)

# The union() after extrude will fuse them into a single solid if they overlap
solid1 = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(radius)
    .extrude(height)
)
solid2 = (
    cq.Workplane("XY")
    .moveTo(*center2)
    .circle(radius)
    .extrude(height)
)
solid = solid1.union(solid2)

# Select only the side/intersection edges for filleting
side_edges = solid.edges("|Z")
if side_edges.size() > 0:
    solid = solid.edges("|Z").fillet(0.025)

# Chamfer top and bottom faces
solid = solid.faces("<Z or >Z").chamfer(0.015)

solid.val().exportStl("MCTS_with_CoT.stl")