import cadquery as cq

radius_large = 0.489821
radius_small = 0.319623
center_offset = 0.260308
extrude_height = 0.006808
center1 = (-center_offset / 2, 0)
center2 = (center_offset / 2, 0)

# Create a 2D shape with two large circles
sketch = (
    cq.Workplane('XY')
    .center(center1[0], center1[1])
    .circle(radius_large)
    .center(center2[0] - center1[0], center2[1] - center1[1])
    .circle(radius_large)
)

# Create the two small circles to cut
cut_sketch = (
    cq.Workplane('XY')
    .center(center1[0], center1[1])
    .circle(radius_small)
    .center(center2[0] - center1[0], center2[1] - center1[1])
    .circle(radius_small)
)

# Extrude the base 2D geometry
solid = sketch.extrude(extrude_height)

# Cut the small circles from the extruded solid
result = solid.cut(cut_sketch.extrude(extrude_height))

# Export as STL
result.val().exportStl('CTP.stl')