from cadquery import cq

# Step 1: Create the main square profile of the object
main_square = cq.Workplane("XY").rect(1.1056,1.22951)

# Step 2: Add two small rectangles to the left and right edges of the square
rectangle_length = 1.76342
rectangle_width = 0.368852
rectangle_height = 2 * rectangle_width
left_rectangle = cq.Workplane("XY").rect(rectangle_length, rectangle_width).translate(vec=(-1.1056/2 - rectangle_length/2, 0, 0))
right_rectangle = cq.Workplane("XY").rect(rectangle_length, rectangle_width).translate(vec=(1.1056/2 + rectangle_length/2, 0, 0))

# Step 3: Center the rectangles along the horizontal centerline of the square
# This step is already considered in the translation of the rectangles

# Step 4: Ensure the sketch is closed to allow extrusion
# This step is already considered by using the rect method which creates a closed sketch

# Step 5: Extrude the entire sketch to form the final 3D object
extruded_depth = 0.122951
result = (main_square.add(left_rectangle).add(right_rectangle)).extrude(extruded_depth)

# Save the result to an STL file
result.val().exportStl("Const.stl")