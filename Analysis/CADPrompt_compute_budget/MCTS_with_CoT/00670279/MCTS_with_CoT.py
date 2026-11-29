import cadquery as cq

outer_diameter = 1.5
height = 0.26068
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction

# Step 1: Create the base cylinder (XY plane, centered at origin)
ring = cq.Workplane('XY').circle(outer_diameter / 2).extrude(height)

# Step 2: Cut the central hole
ring = ring.faces('>Z').workplane().circle(inner_diameter / 2).cutThruAll()

# Step 3: Extrude (translate) the ring along the y-axis (since CadQuery extrudes shapes along Z, but to match y-axis extrusion, rotate)
# Rotate the ring so its axis is along Y instead of Z
ring = ring.rotate((0, 0, 0), (1, 0, 0), 90)

# Step 4: Move the base of the ring to align with the origin after rotation (now the bottom is at y = -height/2)
ring = ring.translate((0, height / 2, 0))

ring.val().exportStl("MCTS_with_CoT.stl")