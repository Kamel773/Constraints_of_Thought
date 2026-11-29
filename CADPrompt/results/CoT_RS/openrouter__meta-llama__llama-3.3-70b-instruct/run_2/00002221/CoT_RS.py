from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly()
# Define the dimensions of the rectangles
length = 0.0625
width = 0.75
height = 0.0034
# Create the first rectangle (wall)
wall = (cq.Workplane("XY")
          .rect(length, width)
          .extrude(height))
# Create the second rectangle (floor)
floor = (cq.Workplane("XY")
          .rect(width, length)
          .extrude(height)
          .rotate((0,0,1), (0,0,0), 90))
# Add the rectangles to the assembly
assembly.add(wall)
assembly.add(floor.translate((0, -length/2, 0)))
# Save the assembly as an STL file
assembly.val().exportStl("CoT_RS.stl")