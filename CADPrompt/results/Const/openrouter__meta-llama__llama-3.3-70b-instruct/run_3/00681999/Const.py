from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
rectangle = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Step 2: Define the dimensions of the square cutout
square_cutout_side = 0.25

# Step 3: Position the square cutout on the rectangle
square_cutout = (cq.Workplane("XY")
                .rect(square_cutout_side, square_cutout_side)
                .translate((0.75 / 2 - square_cutout_side / 2, 0.5 / 2 - square_cutout_side / 2, 0))
                .extrude(0.25))

# Step 4: Perform a subtraction operation to create the cutout in the rectangle
result = rectangle.cut(square_cutout)

# Step 5: Extrude the resulting shape to form the final 3D object with specified depth
final_object = result

final_object.val().exportStl("Const.stl")