from cadquery import cq

# Define the height and diameter of the cylinder
height = 0.75
radius = 0.419231 / 2

cq = cq.Workplane('XY').moveTo(-0.09259, -0.022198).circle(radius).moveTo(0.082574, 0.01872).circle(radius)
result = cq.extrude(distance=height, combine=True, taper=0)
result = result.translate((0, 0, height/2))
result.val().exportStl("CoT_RS.stl")