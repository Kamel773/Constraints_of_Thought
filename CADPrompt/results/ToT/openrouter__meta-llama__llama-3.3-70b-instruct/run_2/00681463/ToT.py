from cadquery import Workplane, Assembly

# Create a new CADQuery assembly
assembly = Assembly()

# Define the dimensions of the rectangular object
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Create the rectangular object
rectangular_object = (Workplane("XY")
                    .rect(length, width)
                    .extrude(height)
                    .edges("<>Z").fillet(fillet_radius))

# Add the rectangular object to the assembly
assembly.add(rectangular_object)

# Export the assembly as an STL file
assembly.val().exportStl("ToT.stl")