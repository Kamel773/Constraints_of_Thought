# Import the cadquery library
from cadquery import cq

# Create a new CADQuery assembly is not needed in this case

# Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
sector_sketch = cq.Sketch()
sector_sketch.arc((0, 0), 0.18, 0, 180)
sector_sketch = sector_sketch.close()

# Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane
tmp = cq.Workplane('XZ').placeSketch(sector_sketch)
obj = tmp.extrude(cq.Workplane('XY').rect(0.0075, 0.750037).center(-0.00375, 0).val())

# Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.1799 units
sector_sketch_2 = cq.Sketch()
sector_sketch_2.arc((0, 0), 0.1799, 0, 180)
sector_sketch_2 = sector_sketch_2.close()

# Use this second sketch to negatively extrude through the original object to cut out the inside
obj = obj.faces().workplane().placeSketch(sector_sketch_2).cutBlind(-0.750037)

# Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis
obj = obj.translate((0.180047, -0.37515, 0)).rotate((0,0, 1), 180)

# Save the output as an STL file
obj.val().exportStl('ToT.stl')