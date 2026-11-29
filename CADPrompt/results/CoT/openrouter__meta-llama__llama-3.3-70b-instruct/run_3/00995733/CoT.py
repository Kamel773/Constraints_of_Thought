from cadquery import cq

# Define the dimensions
horizontal_length = 0.024896
vertical_length =0.752339
depth =0.018672

# Draw the sketch
sketch = (cq.Sketch()
            .segment((0, 0), (horizontal_length, 0))
            .spline([(horizontal_length, 0), (horizontal_length + vertical_length / 2, vertical_length / 2), (horizontal_length, vertical_length)])
            .segment((horizontal_length, vertical_length), (0, vertical_length))
             )

# Create a CadQuery part from the sketch and extrude it
result = (cq.Workplane("XY")
          .placeSketch(sketch)
          .extrude(depth)
           )

# Save the result to an STL file
result.val().exportStl("CoT.stl")