from cadquery import cq

# Create a new CadQuery assembly
plate = (cq.Workplane("XY")
             # Create a rectangle with dimensions 0.231564 units in length, 028954units in width
             .rect(0.231564, 0.028954)
             # Extrude it to a height of 0.926255 units
             .extrude(0.926255)
           )

# Sketch a smaller rectangle inside the original rectangle
hole = (cq.Workplane("XY")
          # Create a smaller rectangle with dimensions 0.12897 units in length and 007877 units in width
          .rect(0.12897, 0.007877)
          # Position this smaller rectangle at the bottom of the original object
          .translate((0, 0, 0.005463))
          # Negatively extrude this smaller rectangle to create a rectangular hole in the original object
          .extrude(-0.479215)
         )

# Cut the hole from the plate
result = plate.cut(hole)

# Adjust the position of the entire part by translating it
result = result.translate((-0.050509,0.014477, 0.286873))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")