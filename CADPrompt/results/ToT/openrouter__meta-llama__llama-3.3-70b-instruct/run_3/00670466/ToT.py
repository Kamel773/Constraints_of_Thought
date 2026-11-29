from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(0.150756, 0.001) # sketch the base of the triangle
       .extrude(0.001) # create a small 3D object for the base
       .faces("<Z") # select the top face
       .workplane() # create a new workplane on the top face
       .moveTo(0, 0.075378) # move to the midpoint of the base
       .lineTo(0.075378, -0.075378) # draw a line to one of the vertices
       .lineTo(-0.075378, -0.075378) # draw a line to the other vertex
       .close() # close the triangle
       .extrude(1.5) # extrude the triangle to the desired height
       .faces(">Z") # select the top face
       .workplane() # create a new workplane on the top face
       .rect(0.150756, 0.001) # sketch the base of another triangle
       .extrude(-0.188445) # extrude the triangle downwards
)
tot.val().exportStl("ToT.stl")