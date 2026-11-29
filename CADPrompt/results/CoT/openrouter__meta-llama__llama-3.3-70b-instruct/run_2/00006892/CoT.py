from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the dimensions of the rectangular prism
length = 1.5
width = 0.52105
height = 0.15789

diameter = 0.5 * length + 2 * 0.067116
radius = diameter / 2

# Create the rectangular prism
rect_prism = (cq.Workplane("XY")
              .rect(width, length)
              .extrude(height)
              )

# Create the semi-circle shape to be cut out
semi_circle = (cq.Workplane("XY")
                .move(-length/2 + radius, 0)
                .circle(radius).extrude(height)
                )

# Cut out the semi-circle shape from the rectangular prism
result = rect_prism.cut(semi_circle)

# Save the result as an STL file
result.val().exportStl("CoT.stl")