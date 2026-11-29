from cadquery import cq

# Define the rectangular base plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Define the circular holes
hole1_diameter = 0.301003
hole1_center_x = 0.446488
hole1_center_y = 0.050167

hole2_diameter = hole1_diameter
hole2_center_x = hole1_center_x + hole1_diameter + 0.050167
hole2_center_y = hole1_center_y

hole3_diameter = hole1_diameter
hole3_center_x = hole2_center_x + hole2_diameter + 0.050167
hole3_center_y = hole1_center_y

# Create the rectangular base plate
plate = cq.Workplane('XY').rect(length, width).extrude(height)

# Cut out the circular holes
hole1 = cq.Workplane('XY').circle(hole1_diameter/2).extrude(height)
hole1 = hole1.translate((hole1_center_x, hole1_center_y, 0))
plate = plate.cut(hole1)

hole2 = cq.Workplane('XY').circle(hole2_diameter/2).extrude(height)
hole2 = hole2.translate((hole2_center_x, hole2_center_y, 0))
plate = plate.cut(hole2)

hole3 = cq.Workplane('XY').circle(hole3_diameter/2).extrude(height)
hole3 = hole3.translate((hole3_center_x, hole3_center_y, 0))
plate = plate.cut(hole3)

# Rotate the final part 180 degrees around the Z-axis
plate = plate.rotate((0,0,1), (0,0,0), 180)

# Export the final part as an STL file
plate.val().exportStl("Const.stl")