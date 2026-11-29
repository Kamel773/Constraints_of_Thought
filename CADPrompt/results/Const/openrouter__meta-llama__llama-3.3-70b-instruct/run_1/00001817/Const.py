from cadquery import cq

def create_table():
    # Create the table top
    table_top = cq.Workplane('XY').rect(1.20302, 0.55872).extrude(0.020134)

    # Create a single table leg
    leg_length = 0.060403
    leg_width = 0.060403
    leg_height = 0.75
    leg = cq.Workplane('XY').rect(leg_length, leg_width).extrude(leg_height)

    # Position the legs at each corner of the table top
    leg1 = leg.translate((0, 0, -leg_height))
    leg2 = leg.translate((1.20302 - leg_length, 0, -leg_height))
    leg3 = leg.translate((0, 0.55872 - leg_width, -leg_height))
    leg4 = leg.translate((1.20302 - leg_length, 0.55872 - leg_width, -leg_height))

    # Combine the table top and legs into a single assembly
    table = table_top.union(leg1).union(leg2).union(leg3).union(leg4)

    return table

# Create and export the table
table = create_table()
table.val().exportStl('Const.stl')