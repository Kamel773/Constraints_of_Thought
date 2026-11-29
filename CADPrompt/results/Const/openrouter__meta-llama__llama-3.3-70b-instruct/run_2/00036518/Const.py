from cadquery import cq

# Create a cylinder with specific dimensions
d = 0.375
h = 0.691189
cylinder = cq.Workplane('XY').circle(d/2).extrude(h)

# Define the cutting plane's starting point at the base of the cylinder
start_point = (0, 0, 0)

# Define the cutting plane's ending point at the top of the cylinder
end_point = (0, 0, h)
length_along_top = 0.208765

# Define the cutting plane's angle and intersection with the cylinder
import math
angle = math.atan(length_along_top / h)

# Define the cutting plane
cutting_plane = cq.Workplane('XY').lineTo(length_along_top, 0).lineTo(0, h).close().extrude(-d/2, both=True)

# Slice the cylinder using the cutting plane
sliced_cylinder = cylinder.cut(cutting_plane)

# Rotate and adjust the final object for proper orientation and positioning
final_object = sliced_cylinder.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 0, -h/2))

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")