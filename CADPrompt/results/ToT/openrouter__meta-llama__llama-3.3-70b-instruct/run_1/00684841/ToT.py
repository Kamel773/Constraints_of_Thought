from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
sector_sketch = cq.Sketch('XZ')
sector_sketch.arc((0, 0), 0.18, 0, 180)

# Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane
path_rect = cq.Sketch('XY')
path_rect.rect(-0.00375 - 0.0075 / 2, -0.750037 / 2, 0.0075, 0.750037)
extruded_sector = sector_sketch.extrude(path_rect, 'Z')

# Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.1799 units
inner_sector_sketch = cq.Sketch('XZ')
inner_sector_sketch.arc((0, 0), 0.1799, 0, 180)

# Negatively extrude through the original object to cut out the inside
inner_extruded_sector = inner_sector_sketch.extrude(path_rect, 'Z')
result = extruded_sector.cut(inner_extruded_sector)

# Translate the final object to (0.180047, -0.375015, 0) and rotate it 180 degrees around the Z-axis
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 1), 180)

# Save the output as an STL file
result.val().exportStl('ToT.stl')