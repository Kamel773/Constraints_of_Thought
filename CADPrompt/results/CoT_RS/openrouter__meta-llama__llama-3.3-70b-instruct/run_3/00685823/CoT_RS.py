from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

# Define the circular cutout diameter
diameter = 0.2625
radius = diameter / 2

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(length, width).extrude(length)

# Create a circular cutout at the top-right corner
cutout = cq.Workplane('XY').moveTo(length - radius, width - radius).circle(radius).extrude(-length)

# Cut out the circular section from the square
result = result.cut(cutout)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")