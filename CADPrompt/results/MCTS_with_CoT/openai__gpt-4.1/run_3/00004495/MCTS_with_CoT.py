import cadquery as cq
outer_diameter = 0.85714
inner_diameter = 0.535714
height = 0.75
fillet_radius = 0.02
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
result = result.faces('>Z').workplane().hole(inner_diameter, height)
wall_thickness = (outer_diameter - inner_diameter) / 2
if fillet_radius < wall_thickness / 2:
    result = result.edges('>Z or <Z').fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")