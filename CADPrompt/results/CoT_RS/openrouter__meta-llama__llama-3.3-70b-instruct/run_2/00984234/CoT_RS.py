from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.982759, 0.124138).extrude(0.827586)  # Extrude the sketch by the desired amount to create a solid

# Cut out two small rectangles from the bottom left and bottom right corners
result = result - cq.Workplane("XY").rect(0.444828, 0.124138).translate((0,-0.124138)).extrude(0.827586)
result = result - cq.Workplane("XY").rect(0.444828, 0.124138).translate((0.982759 - 0.444828, -0.124138)).extrude(0.827586)

# Adjust the final object's position by translating it to center it properly with respect to its width and adjust its height by 0.077586 units
result = result.translate((0, 0, 0.077586))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")