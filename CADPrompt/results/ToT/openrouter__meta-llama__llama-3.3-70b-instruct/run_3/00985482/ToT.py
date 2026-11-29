from cadquery import cq

cq = cq
# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Create a new CadQuery object
result = cq.Workplane("XY").rect(length, width)

# Extrude the trapezoid to form a solid
trapezoid = result.extrude(height)

# Create a trapezoidal hole within the first trapezoid
hole = (cq.Workplane("XY")
       .rect(length - 2 * offset, width - 2 * offset)
       .extrude(height))

# Subtract the hole from the trapezoid to create the final 3D object
final_object = trapezoid.cut(hole)

# Export the final object as an STL file
final_object.val().exportStl("ToT.stl")