from cadquery import cq

# Define the parameters
smaller_hole_diameter = 0.332143
larger_hole_diameter = 0.728571
first_half_height = 0.242143
second_half_height = 0.321568
total_height = 0.56371

# Create a new CAD query object
pipe = cq.Workplane('XY').circle(smaller_hole_diameter / 2).extrude(first_half_height)

# Create the second half of the pipe
second_half = (cq.Workplane('XY')
                  .circle(larger_hole_diameter / 2)
                  .extrude(second_half_height)
                  .translate((0, 0, first_half_height)))

# Combine the two halves
result = pipe.union(second_half)

# Export the result as an STL file
result.val().exportStl('Const.stl')