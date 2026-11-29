import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
# Create the base rectangle
result = cq.Workplane("XY").rect(length, width).extrude(height)
# The rectangle is centered at (0,0), so top-right corner is at (length/2, width/2)
cutout_center = (length/2, width/2)
# Create the circular cutout on the top face and cut through all
result = result.faces(">Z").workplane(origin=(cutout_center[0], cutout_center[1], 0)).circle(diameter/2).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")