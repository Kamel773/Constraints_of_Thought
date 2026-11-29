import cadquery as cq
h = 0.6
d = 1.5
shell_thickness = 0.075
# Create cylinder with base at Z=0
cyl = cq.Workplane('XY').circle(d/2).extrude(h)
# Shell the top face inward by 0.075 units
shelled = cyl.faces('>Z').shell(-shell_thickness)
# Move so base is at Z=-h/2 (centered at origin)
result = shelled.translate((0, 0, -h/2))
result.val().exportStl("MCTS_with_Const.stl")