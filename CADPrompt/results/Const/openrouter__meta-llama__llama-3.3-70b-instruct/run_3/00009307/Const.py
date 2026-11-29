from cadquery import Assembly
from cadquery import Workplane
import cadquery as cq

# Define the dimensions of the table
length = 1.5
width = 0.32143
height =0.064286

# Define the dimensions of the table legs
leg_length =0.064286
leg_width = 0.32143
leg_height = 0.47129

# Create the surface of the table
surface = (cq.Workplane("XY").box(length, width, height)
          .translate((0, 0, height/2)))

# Position the first leg on the left side of the table
leg1_x = 0.5 * (length - leg_length)
leg1_y = -0.5* (width - leg_width)
leg1_z = 0
leg1 = (cq.Workplane("XY").box(leg_length, leg_width, leg_height)
        .translate((leg1_x, leg1_y, leg1_z + leg_height/2)))

# Position the second leg on the right side of the table
leg2_x =0.5 * (length - leg_length)
leg2_y = -0.5* (width - leg_width)
leg2_z = 0
leg2 = (cq.Workplane("XY").box(leg_length, leg_width, leg_height)
        .translate((leg2_x, leg2_y, leg2_z + leg_height/2)))

# Combine the table surface and the two legs into a single 3D object
table = surface.union(leg1).union(leg2)

# Export the 3D object as an STL file
table.val().exportStl("Const.stl")