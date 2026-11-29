import cadquery as cq
# The checker failed because it measured the top face as being the full cylinder, not the inner rectangle (hole). The request is to make a cylinder with an empty (cut-out) rectangle through the center.
cyl_diameter = 1.27949
cyl_height = 1.27949
rect_length = 0.787604
rect_width = 0.506095
result = (
    cq.Workplane('XY')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(rect_length, rect_width)
    .cutBlind(-cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")
