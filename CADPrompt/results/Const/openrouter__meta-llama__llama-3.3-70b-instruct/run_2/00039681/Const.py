from cadquery import cq

diameter1 = 0.332143
height1 = 0.242143
diameter2 = 0.728571
height2 = 0.321568
totalHeight = height1 + height2

# Sketch the cross-section for the first half of the pipe with the smaller hole diameter
crossSection1 = cq.Workplane("XY").circle(diameter1/2).extrude(height1)

# Sketch the cross-section for the second half of the pipe with the larger hole diameter
crossSection2 = cq.Workplane("XY").circle(diameter2/2).extrude(height2)

# Combine the two extruded parts to form the complete pipe
pipe = crossSection1.union(crossSection2.translate((0,0,height1)))

# Export the solid object as an STL file
pipe.val().exportStl("Const.stl")