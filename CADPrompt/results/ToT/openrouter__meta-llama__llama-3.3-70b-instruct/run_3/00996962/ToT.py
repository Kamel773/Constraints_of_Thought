from cadquery import cq

# Define the length and width of the rectangular plate
length = 1.5
width = length * 2/3
height = 0.078171

groove_length = 0.085714
groove_height = height
groove_position = 0.685714

# Create a new CAD query object
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Create a sketch for the slotted groove on the front profile of the plate
groove = cq.Workplane("XY").rect(groove_length, groove_height).translate((groove_position - length/2, 0))

# Subtractively extrude the groove through the centerline of the larger rectangle
result = result.cut(groove.extrude(width))

# Export the final 3D object as an STL file
result.val().exportStl("ToT.stl")