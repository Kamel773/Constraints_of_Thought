# Import the necessary library
from cadquery import cq

# Create a new CadQuery assembly
assy = cq.Workplane("XY")

# Draw the U-shaped sketch
U_shape = (cq.Workplane("XY")
             .rect(0.75, 0.199115)
             .extrude(0.165929)
              # Create a hole in the U-shape to make it U-shaped
             .faces("<Z")
             .rect(0.25, 0.049115)
             .cutThruAll())

# Add the U-shape to the assembly
assy = U_shape  # Update assy with U_shape

# Create the square sketches at the bottom left and right corners
square_left = (cq.Workplane("XY")
                .move(-0.25 + 0.063053, -0.074582)
                .rect(0.126106, 0.225664)
                .extrude(0.165929))

square_right = (cq.Workplane("XY")
                 .move(0.25 - 0.063053, -0.074582)
                 .rect(0.126106, 0.225664)
                 .extrude(0.165929))

# Combine all the shapes into one assembly
result = assy.union(square_left).union(square_right)

# Save the assembly as an STL file
result.val().exportStl("CoT.stl")