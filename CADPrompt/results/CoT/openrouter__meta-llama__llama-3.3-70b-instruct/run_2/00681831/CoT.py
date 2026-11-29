from cadquery import cq

d = 0.955953  # diameter
w = 0.295686  # width
offset = 0.698688  # offset
trapezium_base = 0.163062  # base length of trapezium
trapezium_height = d - offset  # height of trapezium

cq_object = (cq.Workplane("XY")
              .circle(d/2)
              .push((d/2, 0))  # move to the right edge of the circle
              .rect(trapezium_base, trapezium_height, mode="s")  # cut out trapezium
              .cutThruAll()  # cut through all
              .extrude(w)  # extrude the sketch to create the cylinder
              .translate((0, w/2, -0.272116)))  # adjust position

cq_object.val().exportStl("CoT.stl")