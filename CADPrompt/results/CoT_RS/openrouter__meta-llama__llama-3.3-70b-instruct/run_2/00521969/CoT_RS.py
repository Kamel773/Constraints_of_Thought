from cadquery import cq

cq.Workplane("XY")
result = (cq.Workplane("XY")
          .rect(0.74999, 0.73843)
          .extrude(0.11078)
          .edges()
          .fillet(0.038))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")