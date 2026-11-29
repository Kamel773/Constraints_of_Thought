import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
fillet_radius = 0.05
result = cq.Workplane('YZ').circle(outer_diameter/2).extrude(length)
result = result.faces('>X').workplane(centerOption='CenterOfMass').circle(inner_diameter/2).cutThruAll()
outer_edges = result.edges(cq.selectors.RadiusNthSelector(outer_diameter/2))
if outer_edges.size() > 0:
    result = result.edges(cq.selectors.RadiusNthSelector(outer_diameter/2)).fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")