import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
radius = diameter / 2.0
wp = cq.Workplane("XY")
# Create the base rectangle
rect = wp.rect(length, width).extrude(height)
# The top-right corner coordinates on the XY plane
corner_x = length / 2.0
corner_y = width / 2.0
# Switch to the bottom face (<Z), create a workplane at that face
# Cut the circle at the top-right corner
result = rect.faces("<Z").workplane(origin=(corner_x, corner_y)).hole(diameter)
result.val().exportStl("MCTS_with_Const.stl")
