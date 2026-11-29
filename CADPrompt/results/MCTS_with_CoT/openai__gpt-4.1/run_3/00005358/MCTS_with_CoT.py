import cadquery as cq
outer_diameter = 1.5
inner_diameter = 1.45232
height = 0.01463
fillet_radius = 0.01
result = cq.Workplane("XY").cylinder(height, outer_diameter / 2)
# Cut the hole all the way through
result = result.faces("<Z").workplane().hole(inner_diameter, depth=height)
# Select only valid edges for fillet (outer vertical cylinder edge)
outer_edges = result.edges("|Z and >Y").vals()
if outer_edges:
    result = result.edges("|Z and >Y").fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")