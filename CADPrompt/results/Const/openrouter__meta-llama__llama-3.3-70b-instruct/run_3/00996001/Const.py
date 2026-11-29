from cadquery import cq

# Define the dimensions of the U-shaped sketch
width_horizontal = 0.083333
width_vertical = 2 * width_horizontal

# Create a U-shaped sketch with the given dimensions
sketch = (cq.Sketch()
              .rect(width_horizontal, width_vertical, centered=(True, False))
              .translate((width_horizontal/2, 0)).rotate(90)
              .rect(width_horizontal, width_vertical, centered=(True, False))
              .translate((-width_horizontal/2, 0)).rotate(90)
              .consolidate()
              )

# Extrude the U-shaped sketch to form the inverted table
height = 0.475
object = sketch.extrude(height)

# Define the dimensions of the circular hole
diameter_hole = 0.1375
radius_hole = diameter_hole / 2

# Create a circular hole at the center of the horizontal surface
hole = cq.Workplane('XY').circle(radius_hole).extrude(height)

# Combine the inverted table and the circular hole using Boolean operations
final_object = object.cut(hole)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")