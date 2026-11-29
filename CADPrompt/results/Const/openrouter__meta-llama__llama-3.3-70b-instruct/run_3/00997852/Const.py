from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_plate = (cq.Workplane("XY")
                 .rect(1.5, 0.153061)
                 .extrude(0.918367))

# Step 2: Sketch a smaller rectangle on top of the base, centered at the same point.
smaller_rectangle = (cq.Workplane("XY")
                      .rect(1.43878, 0.841837))

# To center the smaller rectangle, calculate the position
x_pos = (1.5 - 1.43878) / 2
y_pos = (0.153061 - 0.841837) / 2

smaller_rectangle = (cq.Workplane("XY")
                      .translate((x_pos, y_pos, 0))
                      .rect(1.43878, 0.841837))

# Step 3: Extrude the smaller rectangle upwards to form a tiered appearance.
tiered_object = (base_plate
                 .union(smaller_rectangle
                         .extrude(0.918367 + 0.229592)))

tiered_object.val().exportStl("Const.stl")