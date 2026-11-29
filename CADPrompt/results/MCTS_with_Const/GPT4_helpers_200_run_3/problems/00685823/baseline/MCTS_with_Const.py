import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
# Create the base rectangle
result = cq.Workplane("XY").rect(length, width).extrude(height)
# Identify the top face
faces = result.faces("+Z")
# The rectangle is centered at (0,0), so top-right corner is at (length/2, width/2)
cutout_center = (length/2, width/2)
# Cut the circular quadrant from the top-right corner
result = faces.workplane(centerOption="CenterOfBoundBox").center(*cutout_center).circle(diameter/2).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")