from cadquery import cq

# Define the dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Step 1: Create the rectangular base plate
rectangle = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Step 2 & 3: Define the center and create the circular hole
center_x = length / 2
center_y = width / 2
hole = (
    cq.Workplane('XY')
    .circle(hole_diameter / 2)
    .extrude(height)
    .translate((center_x, center_y, 0))
)

# Step 4: Subtract the hole from the rectangle
result = rectangle - hole

# Export the result as an STL file
result.val().exportStl('Const.stl')