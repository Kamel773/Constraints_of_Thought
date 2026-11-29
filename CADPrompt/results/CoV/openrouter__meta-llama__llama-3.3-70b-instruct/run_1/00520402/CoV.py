import cadquery as cq

cov = (cq.Workplane('XY')
            .cylinder(0.078575/2, 0.75)
            .cut(cq.Workplane('XY').cylinder(0.058318/2, 0.75))
            .cut(cq.Workplane('XY').circle(0.078654/2).extrude(-0.75).translate((0, 0, 0.375)).rotate(cq.Vector(0, 0, 0), cq.Vector(0, 1, 0), 90))
            )

cov.val().exportStl('CoV.stl')