from cadquery import cq

# Create a rectangular base sketch with dimensions 0.19091 units by 0.01705 units, centered at the origin.
result = (cq.Workplane("XY")
             .rect(0.19091, 0.01705)
             .extrude(0.75)
             )

# Position the resulting prism such that its center aligns with the origin in the 3D space.
# This step is implicitly handled by CadQuery as the rectangle is created centered at the origin

# Verify the final positioning and dimensions of the rectangular prism to ensure it matches the specified requirements.
# This step is more of a manual verification and does not require code

# Export the result to an STL file
result.val().exportStl("MCTS.stl")