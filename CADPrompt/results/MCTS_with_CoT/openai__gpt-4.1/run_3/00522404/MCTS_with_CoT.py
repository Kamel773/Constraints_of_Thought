import cadquery as cq

# Step 1: Sketch the base square on the X-Z plane ("XZ" in CadQuery), centered at the origin
base_length = 0.307377
base_width = 0.307377
base_thickness = 0.012295
pillar_width = 0.184426
pillar_length = 0.307377
pillar_height = 0.737705

# Create the base
result = cq.Workplane("XZ").center(0, 0).rect(base_length, base_width).extrude(base_thickness)

# Step 2: Sketch and extrude the main pillar body on top of the base
result = result.faces(">Y").workplane(centerOption="CenterOfMass").rect(pillar_length, pillar_width).extrude(pillar_height)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")