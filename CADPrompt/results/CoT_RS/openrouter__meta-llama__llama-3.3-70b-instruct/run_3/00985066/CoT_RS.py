from cadquery import cq

table = (cq.Workplane("XY")
           .rect(0.35, 1.175) # horizontal section
           .extrude(0.025) # height of horizontal section
           .faces("<Z") # select the bottom face
           .workplane() # create a new workplane
           .rect(0.05, 0.35) # upright column
           .extrude(0.725) # height of upright column
           .faces(">Z") # select the top face of the column
           .workplane() # create a new workplane
           .rect(0.05, 0.35) # upright column
           .extrude(0.725) # height of upright column
           .faces(">Z") # select the top face of the column
           .workplane() # create a new workplane
           .rect(1.175, 0.35) # horizontal section
           .extrude(0.025) # height of horizontal section
)

# Save the output as an STL file
table.val().exportStl("CoT_RS.stl")