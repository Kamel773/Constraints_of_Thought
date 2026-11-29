import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(0.448905, 0.75)
   .extrude(-0.136861)
   .faces("<Z")
   .rect(0.328467, 0.229927)
   .extrude(0.136861 + 0.1)
   .translate([0.060219, 0, 0])
   .union(
        cq.Workplane("XY")
       .rect(0.328467, 0.229927)
       .extrude(0.136861 + 0.1)
       .translate([0.060219, 0, 0])
       .mirror(cq.Vector(1, 0, 0)) # Mirror around Y axis by providing the vector
    )
   .fillet(0.01)
).val().exportStl("MCTS_with_Const.stl")