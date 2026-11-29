import cadquery as cq

derived_shape = (cq.Workplane('XY')
                     .circle(0.533654 / 2)
                     .extrude(0.75))

inner_hole = (derived_shape.faces('>Z')
                 .circle((0.533654 -0.017308 * 2) / 2)
                 .extrude(-0.75))

result = derived_shape.cut(inner_hole)
result = result.union(cq.Workplane('XY').circle(0.533654 / 2).extrude(0.75)) # extrude the circle to create a solid
result = result.faces('<Z').circle(0.090144/ 2).extrude(-0.034616)
result.val().exportStl('CoV.stl')