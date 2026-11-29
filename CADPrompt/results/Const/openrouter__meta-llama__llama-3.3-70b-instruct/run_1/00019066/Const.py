from cadquery import Assembly, Workplane
import cadquery as cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 0.345
width = 0.0024
base_plate_part = Workplane().rect(length, width).extrude(0.01)
base_plate = Assembly()
base_plate.add(base_plate_part, name="base_plate")

# Step 2: Verify the relationship between the length and the width of the rectangle.
assert round(length, 4) == round(1.5 * width, 4), "Length is not approximately 1.5 times the width"

# Step 3: Add a very small rectangular rod at one corner of the rectangle.
rod_length = 0.00375
rod_width = 0.75
rod_height = 0.0075
rod_part = Workplane().rect(rod_length, rod_width).extrude(rod_height)
rod = Assembly()
rod.add(rod_part, name="rod")

# Step 4: Specify the relationship between the height of the rod and the length of the rectangle.
assert rod_height == 3 * length, "Rod height is not 3 times the length of the rectangle"

# Step 5: Position the rod at one corner of the rectangle, pointing upwards.
assembly = Assembly()
assembly.add(base_plate_part, name="base_plate")
assembly.add(rod_part, name="rod", loc=cq.Location(cq.Vector(0, 0, 0)))

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")