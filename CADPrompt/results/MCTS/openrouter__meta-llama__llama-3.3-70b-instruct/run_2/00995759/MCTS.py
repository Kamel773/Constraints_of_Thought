from cadquery import cq

# Create a 3D rectangular object with dimensions 0.75 units in length, 0.5 units in width, and 0.375 units in height.
rect_obj = (cq.Workplane("XY")
           .rect(0.75, 0.5)
           .extrude(0.375))

# Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle, aligning its flat edge with the rectangle's surface.
semicircle_sketch = cq.Sketch()
semicircle_sketch.arc((0, 0), (0.26785, 0), (0, -0.26785), (-0.26785, 0))

# Negatively extrude this semi-circle to create a cutout in the original rectangular object.
semicircle_cut = (cq.Workplane("XY")
                .placeSketch(semicircle_sketch)
                .extrude(-0.375, combine=False))

# Combine the rectangular object and the semi-circle cutout.
result = rect_obj.cut(semicircle_cut)

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")