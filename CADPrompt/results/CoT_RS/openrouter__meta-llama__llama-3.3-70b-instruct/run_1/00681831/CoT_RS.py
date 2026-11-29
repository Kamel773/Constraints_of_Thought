from cadquery import cq

d = 0.955953  # diameter
w = 0.295686 # width
base_length = 0.163062 # base length of the trapezium
offset = 0.698688  # offset to calculate the height of the trapezium
height = d - offset  # calculate the height of the trapezium

cq_object = (cq.Workplane('XY')  # create a workplane
           .circle(d/2).extrude(w)  # draw a circle with the specified diameter and extrude it
           .faces('>Z').workplane()  # create a workplane on the top face of the cylinder
           .rect(base_length, height, centered=False)  # draw a rectangle representing the trapezium
           .cutThruAll()  # cut through all the workplanes
           )  # adjust the position of the cylinder

cq_object.val().exportStl("CoT_RS.stl")