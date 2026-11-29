# Import necessary modules
from cadquery import Assembly, Plane, Workplane

# Create a new assembly
asm = Assembly()

# Define variables for the dimensions of the wrench
rect_length = 0.848067
rect_width = 0.197368
circle_diameter1 = 0.157782
circle_diameter2 = 0.196626
hole_diameter = 0.094737

# Create the basic shape of the wrench with rounded ends
wrench = (Workplane('XY')
          .rect(rect_length, rect_width)
          .extrude(rect_width))

# Fillet the edges of the wrench
wrench = (wrench
          .edges().fillet(0.01))

# Create two circular ends
end1 = Workplane('XY').circle(circle_diameter1/2).extrude(rect_width)
end2 = Workplane('XY').translate((rect_length - circle_diameter1, 0)).circle(circle_diameter2/2).extrude(rect_width)

# Combine the basic shape and the two circular ends
wrench = wrench.union(end1).union(end2)

# Create two circular holes within the two circular ends of the wrench
wrench = (wrench
          .faces('<Z').hole(hole_diameter)
          .faces('>Z').hole(hole_diameter))

# Save the output as an STL file
result = wrench.val().exportStl('CoT_RS.stl')