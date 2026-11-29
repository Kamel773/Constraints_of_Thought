from cadquery import cq

# Create a sketch of a rectangle with dimensions 0.982759 units in length and 0.124138 units in width
rect = cq.Workplane('XY').rect(0.982759, 0.124138)

# Cut out two small rectangles from the bottom left and bottom right corners of the sketch
sketch = rect.cut(cq.Workplane('XY').rect(0.444828, 0.124138).translate((0, -0.124138)))
sketch = sketch.cut(cq.Workplane('XY').rect(0.444828, 0.124138).translate((0.982759 - 0.444828, -0.124138)))

# Extrude this entire sketch by 0.827586 units to form the 3D object
obj = sketch.extrude(0.827586)

# Adjust the final object's position by translating it to center it properly with respect to its width and adjust its height by 0.077586 units
final_obj = obj.translate((-(0.982759 / 2), 0.077586, 0))

# Save the final object as an STL file
final_obj.val().exportStl("CoT_RS.stl")