import cadquery as cq
ring_outer_diameter = 1.5
ring_inner_diameter = 1.45232
ring_height = 0.01463
fillet_radius = 0.001
result = cq.Workplane("XY").circle(ring_outer_diameter / 2).extrude(ring_height)
result = result.faces("<Z").workplane().hole(ring_inner_diameter)
# Apply fillet to outer vertical edges (after hole)
result = result.edges("|Z and >Y").fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")