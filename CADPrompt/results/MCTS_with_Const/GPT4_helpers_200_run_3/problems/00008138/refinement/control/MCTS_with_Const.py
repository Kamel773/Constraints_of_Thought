import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2
# The default extrusion is along +Z from z=0 to z=height. To center vertically, extrude symmetrically about z=0.
result = cq.Workplane('XY').circle(outer_radius).circle(inner_radius).extrude(height, both=True)
result.val().exportStl("MCTS_with_Const.stl")