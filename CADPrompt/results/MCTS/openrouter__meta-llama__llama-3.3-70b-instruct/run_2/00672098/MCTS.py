from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.337772 units in length, 0.75 units in width
base_rect = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Step 1 (continued): Sketch a smaller rectangle inside it, offset by 0.01816 units from the center on all sides
smaller_rect = cq.Workplane("XY").rect(0.337772 - 2 * 0.01816, 0.75 - 2 * 0.01816).translate((0.01816, 0.01816)).extrude(0.021792)

# Step 2: Cut out the smaller rectangle from the center of the base rectangle to form the U-shaped profile
u_shape = base_rect.cut(smaller_rect)

# Step 3: The U-shaped profile is already extruded in step 1, so no need for further extrusion
u_shape_3d = u_shape

# Step 4: Position the resulting U-shaped object in the desired orientation and location within the CAD environment
# Since we are working with CadQuery, we can simply export the object without explicitly positioning it
result = u_shape_3d.val().exportStl("MCTS.stl")