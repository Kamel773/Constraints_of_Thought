from cadquery import cq

# Define the dimensions of the table
length = 1.5
width = 0.32143
height = 0.064286

# Define the dimensions of the table legs
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Create the surface of the table
surface = (cq.Workplane("XY")
             .rect(length, width)
             .extrude(height))

# Position the first leg on the left side of the table, 1/3 of the table's length from the end
leg1_x = -0.5 * (length - 2 * (length / 3))
leg1_y = 0
leg1_z = 0
leg1 = (cq.Workplane("XY")
           .transformed(offset=(leg1_x, leg1_y, leg1_z))
           .rect(leg_length, leg_width)
           .extrude(height))

# Position the second leg on the right side of the table, 1/3 of the table's length from the end
leg2_x = 0.5 * (length - 2 * (length / 3))
leg2_y = 0
leg2_z = 0
leg2 = (cq.Workplane("XY")
           .transformed(offset=(leg2_x, leg2_y, leg2_z))
           .rect(leg_length, leg_width)
           .extrude(height))

# Combine the table surface and the two legs into a single object
table = surface.union(leg1).union(leg2)

# Export the table as an STL file
table.val().exportStl("Const.stl")