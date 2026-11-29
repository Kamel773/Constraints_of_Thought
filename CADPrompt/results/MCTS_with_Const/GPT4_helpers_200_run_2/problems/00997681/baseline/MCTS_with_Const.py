import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

wp = cq.Workplane("XY")
rect = wp.rect(length, width)
profile = rect.consolidateWires()
vertices = profile.vertices().vals()
min_x = min(v.X for v in vertices)
# Use correct selector syntax: X < value is '<X value', and value should be a number
profile = profile.vertices("<X{:.8f}".format(min_x + 1e-8)).fillet(fillet_radius)
result = profile.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")