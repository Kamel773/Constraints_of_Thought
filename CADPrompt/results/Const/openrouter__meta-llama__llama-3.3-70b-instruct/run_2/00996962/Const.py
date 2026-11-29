from cadquery import cq

# Define the dimensions of the rectangular plate
length = 1.5
width = 1.37143
height = 0.078171

groove_length = 0.085714
groove_height = 0.078171
groove_width = 0.1  # Define the width of the groove

groove_position = 0.685714

# Sketch the rectangle for the plate
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Sketch the smaller rectangle for the groove on the front profile of the plate
groove = cq.Workplane("XY").rect(groove_length, groove_width).extrude(groove_height).translate((groove_position, (width - groove_width) / 2, 0))

# Subtractively extrude the smaller rectangle to create the slotted groove
result = plate.cut(groove)

# Export the result as an STL file
result.val().exportStl("Const.stl")