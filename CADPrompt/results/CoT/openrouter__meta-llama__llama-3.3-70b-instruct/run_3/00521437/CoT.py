from cadquery import cq

# Define the dimensions of the original rectangle
length = 0.03547
width = 1.27689
height = 0.14188

# Define the dimensions of the rectangular holes
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

# Define the padding between the holes
padding = 0.047292

# Calculate the position of the holes
hole_position = (width - hole_width * 2 - padding) / 2

# Create the original rectangle
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Sketch the rectangular holes
result = result.faces('+Z').workplane().rect(hole_length, hole_width).cutThruAll()

# Create the second hole
result = result.faces('+Z').workplane().rect(hole_length, hole_width).translate((hole_position + hole_width + padding, 0)).cutThruAll()

# Translate the final part
result = result.translate((0, 0.111555, -height/2))

# Save the result to an STL file
result.val().exportStl('CoT.stl')