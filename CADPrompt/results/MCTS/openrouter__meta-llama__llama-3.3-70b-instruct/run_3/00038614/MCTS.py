from cadquery import cq

# Define the dimensions
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Create a square base sketch with an outer length and width of 1.5 units,
# taking into account the inside padding of 0.17649 units to determine the inner dimensions.
result = (cq.Workplane("XY")
          .rect(outer_length, outer_width)
          .extrude(extrusion_height)
          .faces("+Z")
          .rect(outer_length - 2 * inside_padding, outer_width - 2 * inside_padding)
          .cutThruAll()
           )

# Align and position the resulting frame to the desired coordinates and orientation in the CAD environment.
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")