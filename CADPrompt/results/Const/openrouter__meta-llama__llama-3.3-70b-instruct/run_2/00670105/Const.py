from cadquery import cq

# Step 1: Create a rectangular base for the lower part of the pentagon.
length = 0.477273
height = 0.2727275

# Step 2: Create a triangular base for the top part of the pentagon.
base_length = 0.204545

# Step 3: Define the points of the pentagonal shape by combining the rectangular and triangular bases.
point1 = (0, 0)
point2 = (length, 0)
point3 = (length, height)
point4 = (height, height)
point5 = (0, height)
point6 = (base_length/2, height + (height * 1))

# Step 4: Create the pentagonal shape using the defined points.
pentagon = cq.Workplane("XY").polyline([point1, point2, point3, point6, point5]).close()

# Step 5: Extrude the pentagonal shape to create a pentagonal prism with a specified width.
width = 0.75
prism = pentagon.extrude(width)

# Export the solid object as an STL file
prism.val().exportStl("Const.stl")