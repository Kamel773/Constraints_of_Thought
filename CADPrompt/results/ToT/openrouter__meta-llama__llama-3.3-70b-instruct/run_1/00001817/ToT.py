from cadquery import cq

table_top = (cq.Workplane("XY")
             .rect(1.20302, 0.55872)
             .extrude(0.020134))

table_leg = (cq.Workplane("XY")
              .rect(0.060403, 0.060403)
              .extrude(0.75))

table = (table_top
        .faces("<Z")
        .fillet(0.01)
        .union(table_leg.translate((0.5*1.20302-0.5*0.060403, 0.5*0.55872-0.5*0.060403, -0.75)))
        .union(table_leg.translate((-0.5*1.20302+0.5*0.060403, 0.5*0.55872-0.5*0.060403, -0.75)))
        .union(table_leg.translate((0.5*1.20302-0.5*0.060403, -0.5*0.55872+0.5*0.060403, -0.75)))
        .union(table_leg.translate((-0.5*1.20302+0.5*0.060403, -0.5*0.55872+0.5*0.060403, -0.75))))

table.val().exportStl("ToT.stl")