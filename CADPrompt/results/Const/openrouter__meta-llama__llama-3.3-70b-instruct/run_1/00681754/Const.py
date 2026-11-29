import cadquery as cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.09115
width = 1.5
height = 0.361568
block = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Sketch a circle at the center of the top face of the rectangular block for the cylinder.
diameter = 0.427203
radius = diameter / 2
cylinder_sketch = cq.Workplane("XY").moveTo(length/2, width/2).circle(radius)

# Step 3: Extrude the circle to form a cylinder with a specified height.
extursion_height = 0.271176
cylinder = cylinder_sketch.extrude(extursion_height)

# Step 4: Combine the rectangular block and the cylinder to form the final 3D object.
result = block.union(cylinder)

# Export the result as an STL file
result.val().exportStl("Const.stl")