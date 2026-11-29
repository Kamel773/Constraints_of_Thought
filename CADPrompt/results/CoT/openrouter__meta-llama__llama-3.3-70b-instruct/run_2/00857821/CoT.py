from cadquery import cq

d = 0.374906
h = 0.1875

circle = cq.Workplane('XY').circle(d/2).center(d/2, d*2 - 0.187124)

# Create a custom polygon
polygon = cq.Workplane('XY').polyline([(0,0), (0,d), ((d*.7) + 0.01883 - 0.0001, d)]).close().extrude(0.001)

# Combine the circle and polygon
shape = circle.union(polygon)

# Extrude the combined shape
model = shape.extrude(h)

# Translate the model to center it vertically
result = model.translate((0,0,-h/2))

# Save the result as an STL file
result.val().exportStl("CoT.stl")