from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

diameter = 0.2625
height = 0.668421

# Create a new CadQuery object
result = (cq.Workplane("XY")
           # Create a square
           .rect(length, width)
           # Extrude the sketch to form the 3D object
           .extrude(height)
           # Create a circular cutout at the top-right corner
           .faces(">Z").cut(cq.Workplane("XY").moveTo(length - diameter/2, width - diameter/2).circle(diameter/2).extrude(-height))
           )

# Save the result as an STL file
result.val().exportStl("CoT.stl")