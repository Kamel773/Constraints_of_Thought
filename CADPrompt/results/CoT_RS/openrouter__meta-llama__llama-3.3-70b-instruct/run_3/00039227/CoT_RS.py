from cadquery import cq

# Create a cylinder with a diameter of 1.27949 units
result = (cq.Workplane("XY")
       .circle(1.27949 / 2)
       .extrude(1)
      )

# Create an empty rectangle in the center of the cylinder with a length of 0.787604 units and a width of 0.506095 units
result = (result
          .faces("<Z")
          .rect(0.787604 / 2, 0.506095 / 2, forConstruction=True)
          .push().circle(0.01).extrude(0.1)
         )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")