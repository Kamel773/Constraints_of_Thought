from cadquery import Assembly, Plane, Sketch, Workplane

# Create a new assembly
ass = Assembly()

# Create a sketch for the U-shaped figure
sketch = Sketch()

# Add a rectangle to the sketch
sketch.rect(0.75, 0.75)

# Add a semi-circle to the sketch
sketch.arc((0, 0), 0.375, 0, 180)

# Create a workplane from the sketch
wp = Workplane('XY').placeSketch(sketch)

# Extrude the sketch to create the 3D object
obj = wp.extrude(0.16071)

# Create a circular cutout at the center of the semi-circle
cutout = Workplane('XY', origin=(0, -0.375, 0)).circle(0.13393).extrude(0.16071)

# Subtract the cutout from the 3D object
obj = obj.cut(cutout)

# Export the 3D object as an STL file
obj.val().exportStl('ToT.stl')