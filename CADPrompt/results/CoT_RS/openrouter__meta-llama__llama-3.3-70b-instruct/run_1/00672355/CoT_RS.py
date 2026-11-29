from cadquery import cq

cq = cq
# Create a workplane to draw on
workplane = cq.Workplane("XY")

# Draw a circle with a diameter of 0.95 units
circle = workplane.circle(0.475)

# Extrude the circle vertically to form a cylinder with a height of 0.475 units
cylinder = circle.extrude(0.475)

# Create a new workplane at the top of the cylinder
workplane_top = cq.Workplane("XY").transformed(offset=(0, 0, 0.475))

# Draw a thin rectangle with a width of approximately 0.76 units and a length of 0.7 units
rectangle = workplane_top.rect(0.38, 0.35).extrude(0.0275)

# Extrude the rectangle vertically to about half the height of the cylinder, approximately 0.2375 units
extruded_rectangle = rectangle.faces("<Z").workplane().rect(0.38,0.35).extrude(-0.2375)

# Combine the cylinder and the extruded rectangle into a single solid
model = cylinder.union(extruded_rectangle)

# Save the model to an STL file
model.val().exportStl("CoT_RS.stl")