from cadquery import cq

# Create a sketch of a rectangle
result = cq.Workplane("XY").rect(0.982759, 0.124138)

# Cut out two small rectangles from the bottom left and bottom right corners
result = result.faces("<Z").fillet(0.01).rect(0.444828, 0.124138).cutThruAll()
if result.val().Volume() > 0:
    result = result.faces("<Z").fillet(0.01).rect(0.444828, 0.124138).translate((0.538931, 0, 0)).cutThruAll()

# Extrude the sketch
result = result.extrude(0.827586)

# Adjust the final object's position
result = result.translate((0, 0, 0.077586))

# Save the result as an STL file
result.val().exportStl("CoT.stl")