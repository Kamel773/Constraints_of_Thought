import cadquery as cq

large_radius = 0.489821
hole_radius = 0.319623
center_offset = 0.260308
thickness = 0.006808

# Create two overlapping circles, extrude as two solids and union them
outer1 = cq.Workplane('XY').circle(large_radius).extrude(thickness)
outer2 = cq.Workplane('XY').center(center_offset, 0).circle(large_radius).extrude(thickness)
unioned = outer1.union(outer2)

# Cut holes out of the unioned object
hole1 = cq.Workplane('XY').circle(hole_radius).extrude(thickness * 2)
hole2 = cq.Workplane('XY').center(center_offset, 0).circle(hole_radius).extrude(thickness * 2)
result = unioned.cut(hole1).cut(hole2)

result.val().exportStl('CTP.stl')