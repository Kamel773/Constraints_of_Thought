from cadquery import cq

table = (cq.Workplane("XY")
           .rect(0.35, 1.175) # horizontal section
           .extrude(0.025) # height of horizontal section
           .faces("<Z") # select the top face
           .workplane() # create a new workplane on the selected face
           .rect(0.05, 0.35).extrude(0.725 - 0.025) # create the first column
           .translate((0.825, 0)) # move to the position of the second column
           .rect(0.05, 0.35).extrude(0.725 - 0.025) # create the second column
           )
table.val().exportStl("ToT.stl")