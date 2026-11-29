from cadquery import cq

# Step 1: Create a sketch of an isosceles trapezium
trapezium = cq.Sketch()
trapezium.segment((0, 0.1875), (0.3 / 2, 0.1875))
trapezium.segment((0.3 / 2, 0.1875), (0.3 / 2, 0))
trapezium.segment((0.3 / 2, 0), (-0.3 / 2, 0))
trapezium.segment((-0.3 / 2, 0), (-0.3 / 2, 0.1875))
trapezium.segment((-0.3 / 2, 0.1875), (-0.225 / 2, 0.1875))
trapezium.segment((-0.225 / 2, 0.1875), (0.225 / 2, 0.1875))
trapezium.segment((0.225 / 2, 0.1875), (0.3 / 2, 0.1875))

# Step 2: Create a face from the trapezium sketch
face = trapezium.close().extrude(0)

# Step 3: Extrude the trapezium to form a prism
prism = face.extrude(0.75)

# Export the solid object
prism.val().exportStl("Const.stl")