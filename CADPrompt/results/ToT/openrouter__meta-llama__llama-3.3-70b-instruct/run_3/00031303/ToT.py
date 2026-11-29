from cadquery import Assembly, Plane, Workplane

# Create a new assembly
ass = Assembly()

# Define the parameters
length = 0.75
width = 0.75
height = 0.16071
diameter = 0.75
cutout_diameter = diameter / 4

# Create a sketch of a filled U-shaped figure
sketch = (Workplane("XY")
           .rect(length, width)
           .edges("<Y")
           .fillet(diameter/2)
           )

# Extrude the sketch to create the 3D object
obj = (sketch.extrude(height)
       )

# Create a circular cutout at the center of the semi-circle
cutout = (Workplane("XY")
           .circle(cutout_diameter/2)
           .extrude(height)
           .translate((0, width/2, 0))
           )

# Subtract the cutout from the 3D object
result = obj.cut(cutout)

# Save the result as an STL file
result.val().exportStl("ToT.stl")