from cadquery import cq

# Create a large cylinder with specified dimensions
result = (cq.Workplane("XY").circle(0.75).extrude(0.375))

# Create a central hole through the cylinder
central_hole = (cq.Workplane("XY").circle(0.09375).extrude(0.375))
result = result - central_hole

# Define the position of smaller holes around the central hole
smaller_hole_offset = 0.24375
smaller_hole_arrangement = "triangular"

# Create three smaller holes with specified dimensions and arrangement
smaller_hole_diameter = 0.1125
smaller_hole1 = (cq.Workplane("XY").center(-smaller_hole_offset, -smaller_hole_offset).circle(smaller_hole_diameter/2).extrude(0.375))
smaller_hole2 = (cq.Workplane("XY").center(0, -smaller_hole_offset).circle(smaller_hole_diameter/2).extrude(0.375))
smaller_hole3 = (cq.Workplane("XY").center(smaller_hole_offset, -smaller_hole_offset).circle(smaller_hole_diameter/2).extrude(0.375))
result = result - smaller_hole1 - smaller_hole2 - smaller_hole3

# Combine all features to form the final 3D object and export it as STL
result.val().exportStl("Const.stl")