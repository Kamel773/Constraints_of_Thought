from cadquery import cq

d = 0.95  # diameter of the circle
h = 0.475  # height of the cylinder
w = 0.76   # width of the rectangle
l = 0.7    # length of the rectangle
rh = 0.0275  # height of the rectangle
ex = 0.2375  # extrude height of the rectangle

# Create a new CadQuery object
result = cq.Workplane("XY").circle(d/2).extrude(h)

# Draw the rectangle on the top surface of the cylinder
result = result.faces(">Z").workplane().rect(w/2, l/2).extrude(rh)

# Extrude the rectangle vertically to complete the 3D model
result = result.faces(">Z").workplane().rect(w/2, l/2).extrude(ex)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")