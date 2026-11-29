from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not needed and causes the error

# Create a sketch of the rectangle and extrude it to form the block
block = (cq.Workplane("XY")
            .rect(1.09115, 1.5)
            .extrude(0.361568)
             )

# Create a sketch of the circle at the center of the top face of the block and extrude it to form the cylinder
radius = 0.427203 / 2
height = 0.271176
cylinder = (block.faces("+Z")
               .workplane(centerOption="CenterOfMass")
               .circle(radius)
               .extrude(height)
                )

# Combine the block and cylinder
result = block.union(cylinder)

# Save the result to an STL file
result.val().exportStl("CoT.stl")