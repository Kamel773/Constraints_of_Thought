from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Define the points of the pentagonal shape
p1= (0, 0)
p2 = (0.477273, 0)
p3 = (0.477273 + 0.204545 / 2, 0.2727275)
p4 = (0.477273 / 2, 0.2727275)
p5 = (0, 0.2727275)

# Create the pentagonal shape using CadQuery's polygon and extrude methods
pentagon = (cq.Sketch()
              .segment(cq.Line().start(*p1).end(*p2))
              .segment(cq.Line().start(*p2).end(*p3))
              .segment(cq.Line().start(*p3).end(*p4))
              .segment(cq.Line().start(*p4).end(*p5))
              .segment(cq.Line().start(*p5).end(*p1))
              )

# Extrude the pentagonal shape to create a pentagonal prism with a width of 0.75units
prism = (cq.Workplane("XY")
           .placeSketch(pentagon)
           .extrude(0.75)
           )

# Save the result to an STL file
result = prism.val().exportStl("CoT_RS.stl")