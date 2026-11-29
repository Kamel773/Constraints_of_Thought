import cadquery as cq

# Step 1: Create the square block
length = 0.990099
width = 0.415842
height = 0.990099
block = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 2: Locate the center of the top face (implicit in next sketches)

# Step 3: Sketch circle for the hole
hole_diameter = 0.471867

# Step 4: Cut a through hole (negative extrusion)
block = (
    block.faces(">Z")
         .workplane(centerOption="CenterOfBoundBox")
         .hole(hole_diameter, height)
)

# Step 5: Sketch annulus (ring) on the top face, concentric with the hole
annulus_inner_diam = 0.471867
annulus_outer_diam = 0.517113
pipe_height = 0.334158

annulus = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(0, 0)
    .circle(annulus_outer_diam / 2)
    .circle(annulus_inner_diam / 2)
    .extrude(pipe_height)
)

# Step 6: Combine the block and the pipe
assembly = block.union(annulus)

# Step 7: Translate the entire model as specified
assembly = assembly.translate((0, -0.207921, 0.025308))

# Export as STL
assembly.val().exportStl("Const.stl")