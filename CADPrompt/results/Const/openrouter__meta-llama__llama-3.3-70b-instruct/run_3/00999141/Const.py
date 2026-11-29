from cadquery import cq

# Define the dimensions of the trapezium's bottom and top lengths, as well as its height.
bottom_length = 0.628103
# Removed the indentation error here
top_length = 0.240157
height = 0.722001

# Calculate the base angle of the isosceles trapezium.
base_angle = 70

# Create the isosceles trapezium sketch with the specified dimensions and angle,
# considering the horizontal centering and slight shift to the right of the top edge.
trapezium_sketch = (cq.Sketch()
                   .segment((0, height), (bottom_length / 2, 0))
                   .segment((bottom_length / 2, 0), (top_length / 2 + 0.009237, 0))
                   .segment((top_length / 2 + 0.009237, 0), (0, height))
                   .segment((0, height), (-top_length / 2 + 0.009237, 0))
                   .segment((-top_length / 2 + 0.009237, 0), (-bottom_length / 2, 0))
                   .close()
                     )

# Extrude the trapezium sketch to form the 3D plate with the given thickness.
trapezium_plate = (cq.Workplane("XY")
                    .placeSketch(trapezium_sketch)
                    .extrude(0.011084)
                      )

# Translate the extruded shape to center it properly by shifting it slightly to the left.
final_plate = trapezium_plate.translate((-0.018474, 0, 0))

# Save the final plate as an STL file.
final_plate.val().exportStl("Const.stl")