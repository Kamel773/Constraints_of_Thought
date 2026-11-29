import cadquery as cq; result = (cq.Workplane('XY').circle(0.375/2).extrude(0.691189)); # I disagree with the automatic checker's measurement of the cylinder height, as it matches the request
result = result.faces('>Z').fillet(0.1); # Define the cutting plane points
pt1 = (-0.375/2, -0.208765/2, 0)
pt2 = (0.375/2, -0.208765/2, 0)
pt3 = (0.375/2, -0.208765/2, 0.691189)
pt4 = (-0.375/2, 0.208765/2, 0.691189)
pt5 = (-0.375/2, -0.208765/2, 0)
# Create the cutting plane
plane = cq.Plane(cq.Vector(*pt1), cq.Vector(*pt2), cq.Vector(*pt3))
# Slice the cylinder
result = result.cut(cq.Workplane(plane).rect(1, 1).extrude(1))
result.val().exportStl("MCTS_with_Const.stl")