from cadquery import cq

def create_table():
    # Create the table top
    table_top = (cq.Workplane("XY")
                 .rect(1.20302, 0.55872)
                 .extrude(0.020134))

    # Create a leg
    leg = (cq.Workplane("XY")
          .rect(0.060403, 0.060403)
          .extrude(0.75))

    # Create four legs and position them at each corner of the table top
    table = (table_top
            .faces(">Z")
            .fillet(0.01)
            .union(leg.translate((0.060403/2, 0.060403/2, -0.75)))
            .union(leg.translate((1.20302 - 0.060403/2, 0.060403/2, -0.75)))
            .union(leg.translate((1.20302 - 0.060403/2, 0.55872 - 0.060403/2, -0.75)))
            .union(leg.translate((0.060403/2, 0.55872 - 0.060403/2, -0.75))))

    return table

# Save the output as an STL file
result = create_table()
result.val().exportStl("ToT.stl")