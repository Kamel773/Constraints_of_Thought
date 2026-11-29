from cadquery import cq

table = (cq.Workplane("XY")
           .rect(0.35, 1.175) # horizontal section
           .extrude(-0.025) # extrude horizontal section
           .faces("<Z") # select bottom face
           .workplane() # create new workplane
           .rect(0.05, 0.35) # upright column
           .extrude(-0.725) # extrude upright column
           .faces("<Z") # select bottom face
           .workplane() # create new workplane
           .rect(0.05, 0.35) # upright column
           .extrude(-0.725) # extrude upright column
           .translate((1.125, 0, 0)) # move second column to the right
           .union() # combine all parts
           .val()
           .exportStl("ToT.stl")
)