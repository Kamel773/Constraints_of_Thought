from cadquery import Assembly, Plane, Sketch

# Create a U-shaped sketch on the X-Y plane
U_sketch = Sketch()
U_sketch.rect(0.75, 0.199115)
U_sketch = U_sketch.mirror('X') # Removed 'origin=' from mirror function
U_sketch = U_sketch.rect(0.75, 0.199115).translate((0, -0.199115))
U_sketch = U_sketch.faces().fillet(0.05)

# Extrude the U-shaped sketch along the Z-axis
U_extrude = U_sketch.extrude(0.165929)

# Create a square sketch at the bottom left corner of the U-shaped object
square_left_sketch = Sketch()
square_left_sketch.rect(0.126106, 0.225664)
square_left_sketch = square_left_sketch.translate((-0.75/2 + 0.126106/2, -0.199115/2 - 0.225664/2))

# Create a square sketch at the bottom right corner of the U-shaped object
square_right_sketch = Sketch()
square_right_sketch.rect(0.126106, 0.225664)
square_right_sketch = square_right_sketch.translate((0.75/2 - 0.126106/2, -0.199115/2 - 0.225664/2))

# Extrude both square sketches along the Z-axis
square_left_extrude = square_left_sketch.extrude(0.165929)
square_right_extrude = square_right_sketch.extrude(0.165929)

# Combine all the extrusions into a single assembly
assembly = Assembly()
assembly.add(U_extrude)
assembly.add(square_left_extrude)
assembly.add(square_right_extrude)

# Save the assembly as an STL file
assembly.val().exportStl("Const.stl")