import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
# Create outer cylinder
result = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)
# Cut inner hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').circle(inner_diameter / 2).cutThruAll()
# Center vertically
result = result.translate((0, 0, height / 2))
result.val().exportStl("MCTS_with_Const.stl")