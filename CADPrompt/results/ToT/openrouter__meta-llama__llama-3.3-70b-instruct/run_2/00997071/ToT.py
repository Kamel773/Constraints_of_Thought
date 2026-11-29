from cadquery import cq

tot = (cq.Workplane("XY")
       # Sketch the main rectangle
       .rect(0.636792, 0.56638)
       # Add two smaller rectangles
       .rect(0.636792 + 0.113207*2, 0.141509).translate((0, 0.56638/2 + 0.141509/2))
       .rect(0.636792 + 0.113207*2, 0.141509).translate((0, -0.56638/2 - 0.141509/2))
       # Combine the shapes
       .combine()
       # Extrude the shape
       .extrude(0.099057)
       # Cut a circular hole
       .faces("<Z")
       .hole(0.318396/2)
       )

tot.val().exportStl("ToT.stl")