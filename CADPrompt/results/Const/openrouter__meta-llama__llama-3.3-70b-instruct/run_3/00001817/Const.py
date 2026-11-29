from cadquery import cq

# Define the dimensions of the table
table_top_length = 1.20302
table_top_width = 0.55872
table_top_height = 0.020134
leg_length = 0.060403
leg_width = 0.060403
leg_height = 0.75
num_legs = 4

def create_table():
    # Create the table top
    table_top = (cq.Workplane("XY").rect(table_top_length, table_top_width).extrude(table_top_height))
    
    # Create a single leg
    leg = (cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height))
    
    # Position each leg at the corners of the table top
    legs = (
        leg.translate((table_top_length / 2 - leg_length / 2, table_top_width / 2 - leg_width / 2, -leg_height)) +
        leg.translate((table_top_length / 2 - leg_length / 2, -table_top_width / 2 + leg_width / 2, -leg_height)) +
        leg.translate((-table_top_length / 2 + leg_length / 2, table_top_width / 2 - leg_width / 2, -leg_height)) +
        leg.translate((-table_top_length / 2 + leg_length / 2, -table_top_width / 2 + leg_width / 2, -leg_height))
    )
    
    # Combine the table top and the legs
    table = table_top.union(legs)
    return table

table = create_table()
table.val().exportStl("Const.stl")