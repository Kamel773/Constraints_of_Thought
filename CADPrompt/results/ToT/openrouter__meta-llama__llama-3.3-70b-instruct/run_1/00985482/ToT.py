from cadquery import cq

tot = (cq.Workplane("XY")
       # Define the dimensions of the trapezoid
       .rect(0.75, 0.340821)
       # Extrude the trapezoid to form a solid
       .extrude(0.031444)
       # Create a trapezoidal hole within the first trapezoid
       .faces("+Z")
       .workplane(centerOption="CenterOfMass")
       .rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166)
       # Extrude the hole through the trapezoid
       .cutThruAll()
       )

tot.val().exportStl("ToT.stl")