from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

diameter = 0.2625
height = 0.668421

# Create a new CadQuery object
result = (cq.Workplane("XY")
           # Create a square with the given dimensions
           .rect(length, width)
           # Extrude the sketch to the given height
           .extrude(height)
           # Create a circular cutout with the given diameter at the top-right corner
           .faces("<Z").workplane().move(length - diameter/2, width - diameter/2).circle(diameter/2).cutThruAll())

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")