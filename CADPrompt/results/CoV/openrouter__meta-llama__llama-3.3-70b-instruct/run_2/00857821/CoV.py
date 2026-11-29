import cadquery as cq

diameter = 0.374906
height = 0.1875

# Create the first workplane with a circle
wp1 = cq.Workplane('XY').moveTo(diameter/2, diameter*2 - 0.187124).circle(diameter/2)

# Create the second workplane with a polygon
wp2 = cq.Workplane('XY').polyline([(0,0), (0,diameter), ((diameter*0.7) + 0.01883 - 0.0001, diameter)]).close()

# Extrude both workplanes and union them
result = wp1.extrude(height).union(wp2.extrude(height))

# Translate the result
result = result.translate((0,0,height/2))

# Export the result as an STL file
result.val().exportStl('CoV.stl')