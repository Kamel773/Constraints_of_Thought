
from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the dimensions of the trapezoid
base_width = 0.767871  # meters
top_width = 1.04978  # meters
height = 0.576632  # meters
length = 0.012814  # meters

# Create the trapezoid using CadQuery's prism and polygon functions
t = result.moveTo(-length/2, -base_width/2).lineTo(-length/2, base_width/2).lineTo(length/2, top_width/2).lineTo(length/2, -top_width/2).close().extrude(height)

# Add the trapezoid to the assembly and apply transformations as needed
t = t.translate((0, 0, height/2)).rotate((0, 0, 0), (0, 1, 0), 90)

# Export the result as an STL file
t.val().exportStl('CoT.stl')
   