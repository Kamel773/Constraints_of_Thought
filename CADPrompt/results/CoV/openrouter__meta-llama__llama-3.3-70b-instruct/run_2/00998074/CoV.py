import cadquery as cq

cq.Workplane("XY")
result = (cq.Workplane("XY")
         .circle(0.358436/2)
         .extrude(1) # extrude to create a 3D object
         .faces("<Z")
         .workplane()
         .rect(0.192347, 0.592709)
         .extrude((7*0.592709)-0.02193)
         .faces("<Z")
         .workplane()
         .move(0.048552, 0.281)
         .circle(0.052367/2)
         .cutBlind(-0.029536))

result.val().exportStl("CoV.stl")