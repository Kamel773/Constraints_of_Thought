from cadquery import cq

# Step 1: Create a rectangular base plate for the L shape
length = 0.75
width = 0.75
height = 0.1875

# Step 2: Define the L shape by creating two rectangles
rect1_length = 0.75
rect1_width = 0.1875
rect2_length = 0.75
rect2_width = 0.5625

# Step 3: Position the two rectangles to form the L shape
rect1_x = 0
rect1_y = 0
rect2_x = 0
rect2_y = 0.1875

# Step 4: Extrude the L shape to create the 3D object
extruded_length = 0.1875
extruded_width = 0.75
extruded_height = 0.1875

# Create the L shape
result = (cq.Workplane("XY")
           .rect(rect1_length, rect1_width)
           .extrude(height)
           .union(cq.Workplane("XY")
                  .rect(rect2_length, rect2_width)
                  .translate((0, rect1_width, 0))
                  .extrude(height))
           )

# Save the result to a STL file
result.val().exportStl("Const.stl")