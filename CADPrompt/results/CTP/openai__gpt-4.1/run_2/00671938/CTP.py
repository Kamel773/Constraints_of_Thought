import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2
c1 = (-0.09259, -0.022198)
c2 = (0.082574, 0.01872)

# Create two circles as separate wires, then extrude and finally fuse them
obj1 = cq.Workplane('XY').moveTo(*c1).circle(radius).extrude(height)
obj2 = cq.Workplane('XY').moveTo(*c2).circle(radius).extrude(height)
result = obj1.union(obj2)
result.val().exportStl("CTP.stl")