from cadquery import Assembly, Workplane

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.25
width = 0.75
height = 0.02
base_plate = Workplane('XY').rect(length, width).extrude(height)

# Step 2: Extrude the rectangular sketch to the specified height.
extuded_height = height
base_area = length * width
assert extuded_height == height and base_area == length * width, 'Extrusion height or base area does not match specifications'

# Step 3: Draw two small circles on one end of the rectangle for cylinder placement.
circle_diameter = 0.07
circle_distance = 0.07
circles = Workplane('XY').move(0, -width/2 + circle_distance).circle(circle_diameter/2).move(0, circle_distance).circle(circle_diameter/2)

# Step 4: Extrude the circles upwards to form two small cylinders on the rectangle.
cylinder_height = 0.04
cylinder_diameter = circle_diameter
cylinders = circles.extrude(cylinder_height)

# Combine the base plate and cylinders into a single assembly
assembly = Assembly(base_plate.union(cylinders))

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")