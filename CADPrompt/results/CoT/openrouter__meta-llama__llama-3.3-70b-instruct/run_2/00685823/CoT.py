from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

# Define the circular cutout diameter
diameter = 0.2625

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Create a square
           .rect(length, width)
           # Extrude the sketch to a height
           .extrude(0.668421)
           # Create a circular cutout at the top-right corner
           .faces("<Z") # select the top face
           .cut(cq.Workplane("XY")
                .moveTo(length - diameter/2, width - diameter/2)
                .circle(diameter/2)
                .extrude(-0.668421) # extrude the circle to cut through the square
                )
           )

# Save the result to an STL file
result.val().exportStl("CoT.stl")