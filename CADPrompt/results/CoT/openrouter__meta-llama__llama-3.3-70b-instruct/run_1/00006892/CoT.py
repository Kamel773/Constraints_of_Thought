from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Define the dimensions of the rectangular prism
length = 1.5
width = 0.52105
height = 0.15789

diameter = 0.5 * length + 2 * 0.067116
radius = diameter / 2

# Create the rectangular prism
prism = (cq.Workplane("XY")
           .rect(width, length)
           .extrude(height)
           )

# Create the semi-circle shape
semicircle = (cq.Workplane("XY")
              .moveTo(width / 2 - radius, 0)
              .circle(radius)
              .extrude(height)
              )

# Cut out the semi-circle shape from the prism
result = prism.cut(semicircle)

# Save the result as an STL file
result.val().exportStl("CoT.stl")