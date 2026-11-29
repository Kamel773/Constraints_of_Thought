import cadquery as cq

# Define the dimensions
length = 0.03547
width = 1.27689
height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585
padding = 0.047292

# Create the base plate
base_plate = cq.Workplane('XY').rect(length, width).extrude(height)

# Sketch the holes
hole1 = cq.Workplane('XY').rect(hole_length, hole_width).extrude(-hole_height)
hole2 = cq.Workplane('XY').rect(hole_length, hole_width).extrude(-hole_height)

# Position the holes
hole1_x = -0.5 * (width - 2 * hole_width - padding)
hole2_x = 0.5 * (width - 2 * hole_width - padding)

# Place the holes
hole1 = hole1.translate((hole1_x, 0, 0))
hole2 = hole2.translate((hole2_x, 0, 0))

# Cut out the holes
result = base_plate.cut(hole1).cut(hole2)

# Translate the final part
result = result.translate((0, 0.111555, -0.5 * height))

# Export as STL
result.val().exportStl('Const.stl')