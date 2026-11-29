from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

# Define the circular cutout diameter
radius = 0.2625 / 2

# Create a new CadQuery object
result = cq.Workplane("XY").rect(length, width).extrude(-0.01)

# Create a circular cutout at the top-right corner
result = result.faces("<Z").workplane().moveTo(length - radius, width - radius).circle(radius).cutThruAll()

# Extrude the sketch to form the 3D object
result = result.faces("<Z").workplane().rect(length, width).extrude(length)

# Save the result as an STL file
result.val().exportStl("CoT.stl")