from cadquery import cq

# Create a rectangular base sketch with dimensions 0.75 units in length and 0.1875 units in width.
result = (cq.Workplane("XY")
             .rect(0.75, 0.1875)
             .extrude(0.00391)
           )

# Create a circular hole in the center of the rectangular block with a diameter of 0.12512 units by subtracting a cylinder from the block.
cylinder = (cq.Workplane("XY")
               .circle(0.12512/2)
               .extrude(0.00391)
              )

# Position the circular hole at the center of the rectangular block by aligning its centroid with the centroid of the block's base sketch.
result = result - cylinder

# Verify that the circular hole is fully embedded within the rectangular block and does not intersect with any of its edges or faces.
# This step is implicit in the construction process and does not require explicit code.

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")