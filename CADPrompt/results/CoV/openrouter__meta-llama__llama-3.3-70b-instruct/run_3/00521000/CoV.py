import cadquery as cq
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
hole_diameter = 0.105429
hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4
result = cq.Workplane('XY').circle(outer_diameter/2).extrude(0.010714).faces('<Z').circle(inner_diameter/2).extrude(0.010714)
result = result.cut(cq.Workplane('XY').circle(hole_diameter/2).center(hole_radius, hole_radius).extrude(0.010714))
result = result.cut(cq.Workplane('XY').circle(hole_diameter/2).center(-hole_radius, hole_radius).extrude(0.010714))
result = result.cut(cq.Workplane('XY').circle(hole_diameter/2).center(0, -hole_radius).extrude(0.010714))
result = result.rotate(cq.Vector(0,0,1), 90)
result.val().exportStl('CoV.stl')