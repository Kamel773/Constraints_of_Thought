import cadquery as cq
height = 0.6
diameter = 1.5
shell_thickness = 0.075
radius = diameter / 2
# Create the cylinder with the base at z=0
cyl = cq.Workplane('XY').circle(radius).extrude(height)
# Shell the top face inward
cyl = cyl.faces('>Z').shell(-shell_thickness)
# Move the cylinder so its base is centered at the origin
cyl = cyl.translate((0, 0, -height/2))
result = cyl
result.val().exportStl("MCTS_with_Const.stl")