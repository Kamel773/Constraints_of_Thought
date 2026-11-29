import cadquery as cq

# Define the dimensions
rect_length = 0.75
rect_width = 0.605769
trap_base = 0.375
trap_side = 0.028846
trap_height = 0.1  # Changed to a non-zero value
extrude_height = 0.018035

# Create a rectangle
rect = cq.Workplane('XY').rect(rect_length, rect_width)

# Select the top face of the rectangle
result = rect.faces('+Z').workplane()  # Changed to '+Z'

# Move to the starting point and draw the trapezoid
result = result.moveTo(-rect_length/2 + trap_side,-rect_width/2 + trap_base/2).line(trap_side, trap_height).line(trap_base, 0).line(-trap_side, trap_height)

# Extrude the result
result = result.extrude(extrude_height)

# Export the result as an STL file
result.val().exportStl('CoV.stl')