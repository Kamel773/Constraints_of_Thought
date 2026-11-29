from cadquery import cq

d = 0.374906
h = 0.1875

# Create a new CADQuery assembly
result = cq.Workplane("XY").moveTo(d/2, d*2 - 0.187124).circle(d/2).moveTo(0,0).polyline([(0,d), ((d*.7) + 0.01883 - 0.0001, d)]).close().extrude(h)

# Translate the object to center it vertically
result = result.translate((0,0,-h/2))

# Export the result as an STL file
result.val().exportStl("ToT.stl")