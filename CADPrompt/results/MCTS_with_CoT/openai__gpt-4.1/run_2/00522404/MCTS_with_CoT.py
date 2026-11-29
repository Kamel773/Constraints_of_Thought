import cadquery as cq
# Step 1: Sketch square base on XZ plane (centered at origin)
base_length = 0.307377
base = cq.Workplane('XZ').rect(base_length, base_length, centered=True)
# Step 2: Extrude the base by 0.012295 units along Y
base = base.extrude(0.012295)
# Step 3: Sketch rectangle (main pillar) on top face, centered
pillar_width = 0.184426
pillar = base.faces('>Y').workplane(centerOption='CenterOfMass').rect(base_length, pillar_width, centered=True).extrude(0.737705)
# Export the final solid
pillar.val().exportStl("MCTS_with_CoT.stl")