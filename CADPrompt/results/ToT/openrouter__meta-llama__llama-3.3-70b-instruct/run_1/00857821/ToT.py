from cadquery import cq

d = 0.374906
h = 0.1875

# Create a new CADQuery assembly
result = cq.Workplane("XY").moveTo(d/2, d*2 - 0.187124).circle(d/2).extrude(h)

# Create the polygon points
p1 = (0, 0)
p2 = (0, d)
p3 = ((d*0.7) + 0.01883 - 0.0001, d)

# Create the polygon
poly = cq.Workplane("XY").polyline([p1, p2, p3]).close().extrude(h)

# Combine the circle and polygon
result = result.union(poly)

# Center the result vertically
result = result.translate((0, -h/2, 0))

# Export the result as an STL file
result.val().exportStl("ToT.stl")