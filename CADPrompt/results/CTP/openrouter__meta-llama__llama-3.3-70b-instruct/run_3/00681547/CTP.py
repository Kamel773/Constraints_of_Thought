import cadquery as cq

dimension_x = 0.043025
 dimension_y = 0.985934
 dimension_z = 1.39258
 radius = (dimension_y - 0.563939) / 2

result = (
    cq.Workplane()
    .rect(dimension_x, dimension_y)
    .extrude(dimension_z)
)

# Apply fillet to all edges
result = result.edges('#Z').fillet(radius)

result.val().exportStl('CTP.stl')