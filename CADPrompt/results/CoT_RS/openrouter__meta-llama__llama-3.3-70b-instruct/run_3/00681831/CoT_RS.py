from cadquery import cq

d = 0.955953  # diameter
w = 0.295686  # width
offset = 0.698688  # offset
trapezium_base = 0.163062 # base length of trapezium
trapezium_height = d - offset  # height of trapezium

# Create a circle with the specified diameter
result = cq.Workplane("XY").circle(d/2)

# Cut out a small isosceles trapezium from the top of the circle
result = (result
    .extrude(w)  # extrude the circle to create a cylinder
    .faces("<Z").workplane().center(0, 0)  # move to the center of the top face of the cylinder
    .rect(trapezium_base, trapezium_height)  # create a rectangle with the base and height of the trapezium
    .cutThruAll()  # cut through all
)

# Adjust the position of the cylinder
result = result.translate([0, w/2, -0.272116])

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")