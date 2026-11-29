
from cadquery import cq

d = 0.374906
h = 0.1875

# Create a circle
circle = cq.Workplane("XY").moveTo(d/2, d*2 - 0.187124).circle(d/2)

# Create a custom polygon
polygon = cq.Workplane("XY").polyline([(0,0), (0,d), ((d*.7) + 0.01883- 0.0001, d)]).close().extrude(0.001)

# Combine the circle and polygon
shape = circle.union(polygon)

# Extrude the combined shape
model = shape.extrude(h)

# Center the model vertically
final_model = model.translate((0,0,-h/2))

# Save the model as an STL file
final_model.val().exportStl("CoT_RS.stl")
   