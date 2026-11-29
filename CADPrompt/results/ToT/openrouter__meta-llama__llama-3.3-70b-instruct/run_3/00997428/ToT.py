from cadquery import cq

cq = cq
# Create a new CAD query object
result = (cq.Workplane("XY").circle(0.251911, forConstruction=False).extrude(0.75)
           .faces("<Z").workplane().circle(0.213158, forConstruction=False).extrude(-0.710526, combine=False)
           .faces("<Z").workplane().rect(0.05921, 0.631579, forConstruction=False).extrude(0.503822, combine=True))
result = result.faces(">Z").workplane(offset=-0.049342).rect(0.05921, 0.631579, forConstruction=False).extrude(0.503822, combine=True)
result.val().exportStl("ToT.stl")