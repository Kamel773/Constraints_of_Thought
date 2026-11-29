from cadquery import cq

# Define the square dimensions
length = 0.668421
width =0.334211

# Define the circular cutout diameter
diameter = 0.2625

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(-0.001)

# Create a circular cutout at the top-right corner of the square
result = result.faces("<Z").workplane().moveTo(length - diameter/2, width - diameter/2).circle(diameter/2).cutThruAll()

# Extrude the sketch to a height of 0.668421 units
result = result.faces("<Z").workplane().rect(length, width).extrude(0.668421)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")