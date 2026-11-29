from cadquery import Assembly, Color

# Create a new CADQuery assembly to define the short cylinder.
assembly = Assembly()

# Define the cylinder's dimensions: diameter and height.
diameter = 1.5
height =0.440903

# Create the cylinder with the specified dimensions, oriented along the X-axis.
from cadquery import cq
result = cq.Workplane("XY").circle(diameter/2).extrude(height)

# Combine the cylinder into the assembly, ensuring it's the sole component.
assembly = Assembly()
assembly.add(result)

# Finalize the CAD object by resolving the assembly.
cad_object = assembly

# Export the CAD object as an STL file
result.val().exportStl("Const.stl")