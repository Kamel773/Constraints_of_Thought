import cadquery as cq

# Step 1: Create the square block
length = 0.990099
width = 0.415842
height = 0.990099
block = cq.Workplane('XY').box(length, width, height, centered=True)

# Step 2: Cut a circular hole through the top center of the block
hole_diameter = 0.471867
block = block.faces('>Z').workplane().hole(hole_diameter)

# Step 3: Create the annulus (pipe wall) sketch on the top face
outer_diameter = 0.517113
inner_diameter = hole_diameter
pipe_height = 0.334158
pipe = (
    cq.Workplane('XY')
    .workplane(offset=height/2)
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(pipe_height)
)

# Step 4: Combine the block and pipe
assembly = block.union(pipe)

# Step 5: Translate the entire assembly as specified
translated = assembly.translate((0, -0.207921, 0.025308))

# Step 6: Export as STL
translated.val().exportStl("CoT_RS.stl")
