from cadquery import cq

# Step 1: Create the base rectangle
rectangle = cq.Workplane("XY").rect(1.5, 0.55102).extrude(0.08347)

# Step 2-3: Define the dimensions and extrusion heights of the squares
right_square_side = 0.438776
right_square_height = 0.280162
left_square_side = (0.25 * right_square_side**2)**0.5
left_square_height = right_square_height / 2

# Step 4: Ensure the surface area of the left square is 75% smaller than the right square
assert round(left_square_side**2, 6) == round(0.25 * right_square_side**2, 6), "Surface area constraint not met"

# Step 5: Establish the relationship between the extrusion heights of the two squares
assert round(right_square_height, 6) == round(2 * left_square_height, 6), "Extrusion height constraint not met"

# Step 6-7: Create the squares and position them on the edges of the rectangle
right_square = cq.Workplane("XY").rect(right_square_side, right_square_side).extrude(right_square_height).translate((0.75 - right_square_side/2, 0, 0))
left_square = cq.Workplane("XY").rect(left_square_side, left_square_side).extrude(left_square_height).translate((-0.75 + left_square_side/2, 0, 0))

# Step 8: Combine the rectangle and squares into a single 3D object
object = rectangle.union(right_square).union(left_square)

# Export the object as an STL file
object.val().exportStl("Const.stl")