import cadquery as cq
# Create a cylinder with diameter 1.5 units and height 0.6 units, base at z=0
cyl = cq.Workplane('XY').circle(1.5/2).extrude(0.6)
# Shell the top face inward by 0.075 units
shell_cyl = cyl.faces('>Z').shell(-0.075)
# Move the cylinder so its base is centered at the origin (base at z=0 --> base at z=-0.3)
result = shell_cyl.translate((0, 0, -0.6/2))
result.val().exportStl("MCTS_with_Const.stl")