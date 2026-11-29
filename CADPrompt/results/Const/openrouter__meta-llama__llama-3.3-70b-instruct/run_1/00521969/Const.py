from cadquery import cq

# Define the dimensions
length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038

# Create a rectangular base plate
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Apply a fillet to the edges of the extruded shape
rounded_square = base_plate.fillet(fillet_radius)

# Export the result as an STL file
rounded_square.val().exportStl("Const.stl")