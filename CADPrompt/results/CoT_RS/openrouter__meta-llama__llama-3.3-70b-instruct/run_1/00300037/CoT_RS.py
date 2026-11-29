from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is removed because cadquery does not have an Assembly class

# Draw a U-shaped sketch
U_shape = (cq.Workplane("XY").rect(0.75, 0.199115).extrude(0.165929)
              .faces("<Z").fillet(0.01))

# Create two square sketches
square_left = (cq.Workplane("XY").translate((-0.375, -0.1122825)).rect(0.126106, 0.225664).extrude(0.165929)
                 .faces("<Z").fillet(0.01))

square_right = (cq.Workplane("XY").translate((0.375, -0.1122825)).rect(0.126106, 0.225664).extrude(0.165929)
                  .faces("<Z").fillet(0.01))

# Add the shapes to the assembly
result = U_shape.union(square_left).union(square_right)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")