import cadquery as cq

diameter = 0.374906
height = 0.1875

result = cq.Workplane('XY').moveTo(diameter/2, diameter*2 - 0.187124).circle(diameter/2)
result = result.extrude(height)
polygon = cq.Workplane('XY').polyline([(0,0), (0,diameter), ((diameter*0.7) + 0.01883 - 0.0001, diameter)]).close()
polygon = polygon.extrude(height)

# Combine result and polygon into a compound
combined = result.union(polygon)

# Extrude and translate the combined shape
result = combined

result.val().exportStl('CoV.stl')