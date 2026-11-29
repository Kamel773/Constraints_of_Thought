from cadquery import cq

# Step 1: Define the base length of the entire profile
base_length = 0.676776

# Step 2: Determine the dimensions and positions of the three triangles
triangle1_peak = 0.102138
triangle1_base_length = base_length * 0.3
triangle2_peak = 0.135891
triangle2_base_length = base_length * 0.4
triangle3_peak = 0.089704
triangle3_base_length = base_length * 0.3
trough1 = 0.059507
trough2 = 0.05773

# Step 3: Create the profile of the three connected triangles
profile = (
    cq.Sketch()
   .segment(cq.Line().start(cq.Vector(0, 0)).end(cq.Vector(triangle1_base_length, 0)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length, 0)).end(cq.Vector(triangle1_base_length / 2, triangle1_peak)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length / 2, triangle1_peak)).end(cq.Vector(0, 0)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length, 0)).end(cq.Vector(triangle1_base_length + (triangle2_base_length / 2), trough1)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length + (triangle2_base_length / 2), trough1)).end(cq.Vector(triangle1_base_length + triangle2_base_length / 2, triangle2_peak)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length + triangle2_base_length / 2, triangle2_peak)).end(cq.Vector(triangle1_base_length + triangle2_base_length, trough2)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length + triangle2_base_length, trough2)).end(cq.Vector(triangle1_base_length + triangle2_base_length + triangle3_base_length / 2, triangle3_peak)))
   .segment(cq.Line().start(cq.Vector(triangle1_base_length + triangle2_base_length + triangle3_base_length / 2, triangle3_peak)).end(cq.Vector(base_length, 0)))
   .consolidate()
)

# Step 4: Extrude the profile to form the 3D object
object = profile.extrude(0.75)

# Step 5: Translate the object along the x-axis
translated_object = object.translate((-0.349931, 0, 0))

# Step 6: Finalize the CAD model with the specified width
final_model = translated_object
final_model.val().exportStl("Const.stl")