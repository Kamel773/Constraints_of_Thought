from cadquery import cq

cq.reset_sequence = lambda: None  # Add this line to define the missing function

cq.reset_sequence()

# Create a cylinder with a specified diameter
radius = 1.27949 / 2
height = 1  # arbitrary height, can be adjusted as needed
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Define the dimensions of the empty rectangle
length = 0.787604
width = 0.506095

# Position the rectangle at the center of the cylinder
rectangle = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(-0.1)  # arbitrary extrusion, can be adjusted as needed
)

# Combine the cylinder and rectangle
result = cylinder.cut(rectangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")