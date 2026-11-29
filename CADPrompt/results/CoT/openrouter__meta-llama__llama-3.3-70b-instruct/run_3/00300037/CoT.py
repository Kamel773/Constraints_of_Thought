# Import the cadquery library
from cadquery import Workplane, Assembly

# Create a new CadQuery assembly
result = Assembly()

# Draw the U-shaped sketch
U_shape = (Workplane("XY")
           .rect(0.75, 0.199115)
           .extrude(0.165929)
             )

# Create the U-shaped object
U_object = U_shape.faces("<Z").fillet(0.01).faces(">Z").fillet(0.01)
result = result.add(U_object)

# Create the left square sketch
left_square = (Workplane("XY")
              .moveTo(-0.375, -0.0995575)
              .rect(0.126106, 0.225664)
              .extrude(0.165929)
                )

# Create the right square sketch
right_square = (Workplane("XY")
               .moveTo(0.623894, -0.0995575)
               .rect(0.126106, 0.225664)
               .extrude(0.165929)
                 )

# Add the squares to the assembly
result = result.add(left_square).add(right_square)

# Save the assembly as an STL file
result.val().exportStl("CoT.stl")