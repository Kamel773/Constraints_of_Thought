import cadquery as cq
cylinder_height = 0.48649
cylinder_radius = 0.75
hole_diameter = 0.243243243243244
# Create the cylinder
result = cq.Workplane('XY').circle(cylinder_radius).extrude(cylinder_height)
# Cut the hole through all from the top face
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0,0).circle(hole_diameter / 2).cutThruAll()
result.val().exportStl('MCTS_with_Const.stl')